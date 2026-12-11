# Method

One leg, one question: how many tokens per second does the model decode when N tokens are already in context. Source: [`scripts/ctxspeed_bench.py`](https://github.com/bisoneer/local-model-battery/blob/main/scripts/ctxspeed_bench.py) in [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery). The 3090 runs used commit `de5596c`.

## What stays fixed

Everything except depth.

| Setting | Value |
|---|---|
| Endpoint | Any OpenAI-compatible server, streaming chat completions |
| Seed | 42 (filler order), temperature 0.0 |
| Thinking | Off. Decode rate does not depend on the channel, and the copy task has to answer on the content channel |
| Decode window | 1,024 tokens requested per trial (the cap) |
| Concurrency | One stream, one request at a time |
| Trials | 2 per depth per task, each on different filler |
| Tasks | `prose` and `copy` |
| Rungs | 512, 8,192, 32,768, 65,536, 131,072, 262,144, 524,288, 1,048,576 tokens |

## The filler

Depth needs real text the model cannot shortcut. Repeated text lets a speculative drafter win on every step and flatters the engine. So the filler is every long string (40+ characters) in the battery's own datasets (writing suite, MMLU, GPQA-Diamond, IFBench, MATH-500, HumanEval+), deduplicated, sorted, shuffled by the seed and joined with blank lines. That is about 1.1 million characters per pass.

Past one pass, later passes shuffle the words inside each piece too, so a second trip through the corpus shares no run of words with the first. Each trial and task gets its own seed (`seed + trial × 101 + task_index × 7`), so no request reuses another's prefix. The corpus is hash-pinned (`a6c3ccf44c764fe6` on every run here).

The prompt is one user turn:

```
Reference text:

<filler>

---

<task>
```

## The two tasks

**prose** (the one every ranking in this repo uses):

> The reference text above is unrelated to this request. Ignore it. Write a long, continuous essay in plain prose, with no lists and no headings, on how the printing press changed the way knowledge spread through Europe. Keep writing.

Output length does not depend on the filler, so this measures decode at that depth. It is the hard case for a speculative drafter.

**copy**:

> Reproduce the final 400 words of the reference text above, word for word. Output only the copied text, with no commentary.

The answer is already in context, so a drafter can gain a lot. The numbers swing with whether the model copies cleanly, so they are not a decode rate. Each trial records `copy_ratio`, the share of the output's 6-word n-grams that also occur in the filler. A model that ignores the instruction shows up as a prose-like row instead of passing.

## Sizing the prompt

The runner measures, it does not trust a tokenizer.

1. **Wrapper cost.** It sends the prompt template with no filler and reads the server's prompt token count. That is the fixed cost of the chat template plus task text (68 to 70 tokens for prose, 47 to 49 for copy on these runs).
2. **Characters per token.** It sends a 16,000-character slice and reads the count (3.09 characters per token on this corpus with the Inkling tokenizer, 3.39 with Flash-Next's).
3. **Fill to depth.** Filler characters = (depth − wrapper) × chars per token.
4. **Resize once.** If the server counts a prompt more than 10% off its target, the runner rescales and resends once, then keeps the correction for that depth's later trials.

Depth is what the server counted, never an estimate, so each row reports `prompt_tokens`.

## What gets timed

Each request streams. The clock splits at the first token:

- **Time to first token (ttft)** = first token time − request start. Prefill plus network. The socket timeout is at least 2 hours, so a deep prefill on a slow host is not clipped.
- **Decode tok/s** = (completion tokens − 1) / (last token time − first token time).
- **Prefill tok/s** = prompt tokens / ttft.

A warm-up generation (64 tokens) runs first so the first trial does not pay for cold kernels. The server's own reported decode rate is stored beside the measured one as a cross-check.

## What counts as a valid trial

A trial counts toward the median only if all of these hold:

- The request succeeded.
- It produced at least 128 completion tokens (a shorter window is too short to call a rate).
- Decode rate is above zero.
- The prompt landed within ±10% of its target depth.

Each table cell is the median of the valid trials. **Retention** is a cell's decode rate over the task's shallowest valid rate.

The `copy` task often fails the 128-token rule because the model stops early. Those trials are dropped, not repaired.

## How the ladder ends

The climb goes shallow to deep and stops at the first rung that fails.

1. **Window gate.** Before it starts, the runner asks the server for its window (`/props`) and skips rungs the window can only refuse. It adds a top rung at the window's usable edge: 97% of (window − decode cap − wrapper).
2. **Failure kinds.** `rejected` (HTTP 4xx), `truncated` (the server clipped the prompt more than 10% short), `timeout` (no first token in time, a practical hardware stop) or `server_failure` (crash or out of memory).
3. **Bisect.** On a `rejected` or `truncated` failure the runner bisects between the last good rung and the failed one until the gap is under 4,096 tokens. A timeout or crash ends the search at once.
4. **Ceiling block.** The result records the deepest depth that worked, the first that failed and why.

Every run in this repo stopped at `served_window`: every rung the window allows ran and nothing failed. The window is a launch setting, so the hardware limit is past it. To look further, relaunch with a bigger window and rerun.

## Reproduce it

```bash
git clone https://github.com/bisoneer/local-model-battery.git
cd local-model-battery
./setup.sh
python3 scripts/ctxspeed_bench.py \
  --model <name the server reports> \
  --endpoint http://<host>:<port>/v1 \
  --thinking off \
  --ctx <window the server was launched with> \
  --tag <label for this run>
```

One run is one engine configuration. Drafter on versus off is two runs on two server launches, compared by their `per_depth` tables. A leg cannot restart the server.

Output: `<output-dir>/ctxspeed.result.json` with `per_trial` (every request), `per_depth` (the medians), `ceiling` and the run facts. The files in [data/raw/](data/raw/) are exactly that.

## Setup of each run here

| Run | Engine | Quant | Window | Drafter | KV cache | Hardware |
|---|---|---|---|---|---|---|
| Inkling 2 Mini FITQ | TensorFold `420bd93-sm86` | FITQ 2.89 bpw | 524,288 | DFlash2 | int8 | RTX 3090 24 GB, 300 W cap, i7-8700K, 64 GB, Ubuntu 24.04 |
| Inkling 2 Mini Maya 240K | Project Maya v1.1.75 (`maya-ik2`) | UD-Q4_K_XL | 245,760 | on | not recorded | same |
| Inkling 2 Mini Maya 1M | Project Maya v1.1.75 (`maya-ik2`) | UD-Q4_K_XL | 1,048,576 | on | not recorded | same |
| Qwen4-35B-A3B | llama.cpp (`qwen4exp` architecture, commit `59b7165`) | UD-Q4_K_XL | 131,072 | none | q8_0, flash attention, 4 slots unified | 2× modded RTX 3080 20 GB, 275 W cap, layer split `-ts 1,1`, 2× Xeon Gold 6138, 262 GiB, Ubuntu 26.04 |
| Qwen3.8-Flash-Next | Strata 0.1.57 (CUDA 13), `iq3_xxs-128k` launch profile | IQ3_XXS (GSQ-RCO), 75.8 GB pack | 131,072 | DFlash2 (`--spec 6`, `--draft-conf 0.35`) | int8, 32,768 resident | 2× modded RTX 3080 20 GB, 275 W cap, layer split auto, same box as the Qwen4 row. Runner at `local-model-battery` commit `3f704af` |
| GLM-5.3-Flash Maya-S v2 | Project Maya 1.1.52 (`maya.py`, CUDA 12.6, sm_86, gcc 13) | IQ2_XXS (three GGUF shards, Maya pack), `--prefill auto`, `--expert-cache auto`, `--vram-reserve-mib 2000` | 262,144 | MTP (`--draft mtp`) | `--kv-streaming on`, one stream | 2× modded RTX 3080 20 GB, 275 W cap, layer split auto, same box as the Qwen4 row. Experts from host RAM and VRAM. Runner at `local-model-battery` commit `3f704af`, depths up to 235,000. 2 trials per depth. |
| Qwen4-35B-A3B FITQ | TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) | FITQ 3.20 bpw, 13.9 GiB on GPU plus a 20.5 GB host-RAM embedding table | 524,288 | DFlash2 | int8, 0.25 GiB prompt cache, one stream | 1× RTX 3090 24 GB, 300 W cap, 64 GB RAM. Wrapper filler and prompts (below). 4 trials per depth. |
| Qwen4-35B-A3B FITQ, stock and Spellbreaker | TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) | FITQ 3.20 bpw (Spellbreaker: heuristic width map, no sensitivity pass) | 196,608 | DFlash2, and a no-drafter pair (`--no-drafts`) | int8, one stream | 1× modded RTX 3080 20 GB per model, 275 W cap, both models at the same time on the two cards of one box, same wrapper filler and prompts as below. 2 trials per depth. Runner at `local-model-battery` commit `3f704af`. |

Setups for the runs not listed here are on their pages in [pages/](pages/).

## The wrapped run (Qwen4 FITQ and Spellbreaker)

The stock leg gave this model invalid trials: it refused the whole request over the writing-suite and IFBench text in the filler, and on the copy task it copied the wrong fragment, answered an embedded question or declined. [`scripts/ctxspeed_robust.py`](scripts/ctxspeed_robust.py) imports the battery's runner and changes only:

- **Filler.** Drops `writing_suite_v1.json` and `ifbench_prompts.json`. MMLU, GPQA, MATH-500 and HumanEval+ remain.
- **Copy target.** The last 400 words of the filler, wrapped in `=====PASSAGE START=====` and `=====PASSAGE END=====`, and named in the task.
- **Prompts.** Task before and after the filler, with a reminder. Prose asks for an essay of at least 1,200 words on how the printing press changed the spread of knowledge in Europe.
- **Trials.** Four per depth on the 3090 runs, two on the 3080 runs.

Sizing, timing, validity and the climb are the battery's. Run it with `LOCAL_MODEL_BATTERY=<path to local-model-battery> python3 scripts/ctxspeed_robust.py --model <name> --endpoint ... --ctx 524288 --thinking off`.

## Known limits of the method

- Two trials per cell. A depth with one valid trial is a single reading, not a median.
- The 10% depth tolerance drops some shallow trials (one 512-token prose trial landed 14.6% over on both Maya runs).
- Decode is measured over 1,024 tokens. Short windows overstate speed on engines that slow as the output grows.
- Single stream. This says nothing about throughput under load.
- A prefix cache can answer part of a long prompt. One FITQ 32K trial hit it (1.0 s to first token instead of 4.5 s), so the table uses the slowest valid trial at each depth for prefill and time to first token, and both trials for decode.
