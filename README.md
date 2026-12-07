# Context Speed

How fast a local model decodes as the prompt gets longer, and how long a prompt the server will take.

Every model here ran the `ctxspeed` leg of [jbrck/local-model-battery](https://github.com/jbrck/local-model-battery). Same seed and request shape at every depth, and only the number of tokens already in context changes. One run (Qwen4 FITQ) used a wrapper with a different filler and prompt, flagged in its row and the caveats. Full method: [METHOD.md](METHOD.md).

## Ranking

One table per GPU, because the GPU decides most of the number. Each is ranked by decode tok/s at 32K tokens, prose task. 32K is the one depth every run reached, so it is the like-for-like column. Rank only compares rows inside a table.

Retention (in parentheses) is decode at the deepest rung over decode at the shallowest rung.

### RTX 3090 24 GB (300 W cap)

| Rank | Model | Config | Decode @ 512 | Decode @ 32K | Decode @ deepest | Deepest prompt | Quality |
|---|---|---|---|---|---|---|---|
| **1** | **Inkling 2 Mini** | FITQ 2.89 bpw, TensorFold, 256K window, DFlash2 drafter | 185.5 | **177.8** | 129.1 (70%) | 253,580 | Good coder, loops often. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md) |
| 2 | Qwen4-35B-A3B | FITQ 3.20 bpw, TensorFold, 524K window, DFlash2 drafter, modified filler | 186.6 | 171.2 | 147.2 (79%) | 516,986 | Speed only, no battery. [Results](https://github.com/jbrck/local-benchmarks/blob/main/hardware/rtx-3090/test/test_context-depth-speed.md#results-qwen4-35b-a3b-fitq-320-bpw-tensorfold) |
| 3 | Inkling 2 Mini | UD-Q4_K_XL, Project Maya, 240K window, drafter on | 123.6 | 110.3 | 74.6 (60%) | 237,154 | Good coder, tool-gate fail. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-maya.md) |
| 4 | Inkling 2 Mini | UD-Q4_K_XL, Project Maya, 1M window, drafter on | 89.5 | 83.2 | 6.5 (7%) | 1,015,652 | Good coder, tool-gate fail. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-maya.md) |

### 2× RTX 3080 20 GB (modded, 275 W cap)

| Rank | Model | Config | Decode @ 512 | Decode @ 32K | Decode @ deepest | Deepest prompt | Quality |
|---|---|---|---|---|---|---|---|
| **1** | **Qwen3.8-Flash-Next** | IQ3_XXS (GSQ-RCO), Strata 0.1.57, 131K window, DFlash2 drafter | 108.2 | **104.1** | 97.1 (90%) | 114,800 | Strong reasoning, weak IFBench. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen3.8-flash-next-gsq-rco.md) |
| 2 | Qwen4-35B-A3B | UD-Q4_K_XL, llama.cpp, 131K window, no drafter, layer split | 103.3 | 81.5 | 54.8 (53%) | 114,792 | Top coder, weak formatting. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md) |

Translation: on the 3090, Inkling FITQ is the fastest at every depth up to its 253K ceiling and holds 70% of its short-prompt speed there. Qwen4 on FITQ is the surprise: 171 tok/s at 32K, within 4% of Inkling, and it is the only run that reached half a million tokens, where it still decodes 147 tok/s (79% of its 512 rate). It did that on a modified filler, so read it as the same hardware and a different prompt (see the caveats). Maya at 1M shows what the bigger window costs on the same card: slower everywhere, 6.5 tok/s at the top. Cause not confirmed. GPU memory use was about the same on both windows, so part of the cache likely spills to system RAM. On the 3080 pair, Flash-Next is the flattest curve in the repo: 108 tok/s at 512 tokens and 97 at 115K (90%), with a 125B-parameter MoE on two 20 GB cards. Qwen4 on llama.cpp starts at 103 tok/s and has the best HumanEval+ and MMLU of the group, but it is the slowest row at 32K. The FITQ build of the same model on the 3090 decodes 2.1 times faster there (171 against 81.5, different card, engine and drafter).

### Depth curves (prose task, median of valid trials)

All values are decode tok/s.

#### RTX 3090 24 GB

| Depth (tokens) | Inkling FITQ 256K | Qwen4 FITQ 524K | Inkling Maya 240K | Inkling Maya 1M |
|---|---|---|---|---|
| 512 | 185.5 | 186.6 | 123.6 | 89.5 |
| 8,192 | 186.8 | 169.4 | 119.5 | 87.6 |
| 32,768 | 177.8 | 171.2 | 110.3 | 83.2 |
| 65,536 | 174.3 | 171.5 | 101.8 | 77.9 |
| 131,072 | 153.3 | 163.1 | 89.4 | 57.8 |
| ~237K to 253K | 129.1 | n/a | 74.6 | n/a |
| 262,144 | n/a | 158.6 | n/a | 28.2 |
| ~507K to 524K | n/a | 147.2 | n/a | 15.6 |
| 1,016,057 | n/a | n/a | n/a | 6.5 |

#### 2× RTX 3080 20 GB (modded)

| Depth (tokens) | Flash-Next 131K | Qwen4 llama.cpp 131K |
|---|---|---|
| 512 | 108.2 (539) | 103.3 (544) |
| 8,192 | 103.3 (7,672) | 97.4 (7,665) |
| 32,768 | 104.1 (32,467) | 81.5 (32,468) |
| 65,536 | 97.4 (66,650) | 64.5 (66,652) |

Cells on the 3080 pair show the prompt tokens the server counted in parentheses, because both landed under their rung target. Flash-Next's curve past 66K ran 94.5 at 86,849, 95.4 at 100,528, 94.8 at 106,926, 95.8 at 111,342 and 97.1 at 114,800 (one trial each, so a band, not a climb). Qwen4 (llama.cpp)'s shallowest rung landed at 544. Past 66K its curve ran 61.5 at 86,840, 57.9 at 100,523, 56.4 at 106,923, 55.3 at 111,337 and 54.8 at 114,792.

Prefill and time to first token per depth: [data/context-speed.csv](data/context-speed.csv). Qwen4 on llama.cpp has none: past 32K the prefix cache answered most of the prompt, so its prefill figures are not cold. Qwen4 FITQ has them at every depth (the prompt cache was 0.25 GiB and time to first token scaled with depth, so they are cold). Flash-Next's prefill and time to first token are filled through 32K only, for the same reason (the copy task logged 9,194 tok/s at 126,634 tokens).

## What this does and does not tell you

- **Hardware differs.** Four runs are one RTX 3090 at a 300 W limit. Flash-Next and Qwen4 on llama.cpp are two modded RTX 3080 20 GB cards at 275 W, each on its own engine and split. The tables are split by GPU for that reason. Do not read a 3080 row against a 3090 row as a statement about the model. It is a statement about that setup.
- **Speculation flatters the drafter rows.** The three Inkling runs, Qwen4 FITQ and Flash-Next have a drafter on. Qwen4 on llama.cpp has none. The prose task makes the drafter's job hard, but it still gets something. Treat the gap to Qwen4 as partly the drafter.
- **The deepest prompt is a window, not a limit.** Every run stopped at the window the server was launched with. On Flash-Next one trial overshot the 131,072 window by 444 tokens and the server refused it, so its climb ended one rung early and bisected below. No run failed on hardware. The hardware ceiling is past every number in the table and unmeasured.
- **One run per config.** Two trials per depth (Flash-Next's depths past 66K are one trial each, from the bisect). The prose spread between trials is under 6% on the Inkling runs. Two is still a small sample.
- **Quality is from a different test.** The quality summary is a few words, and the link goes to the full battery results for that model in [jbrck/local-benchmarks](https://github.com/jbrck/local-benchmarks). `ctxspeed` itself scores nothing but speed. Scores across rows used different thinking settings, context sizes and hardware, and some carry footnotes (regraded MATH-500, capped GPQA items). Read the linked pages before ranking on quality.
- **Qwen4 FITQ used a different filler and prompt.** The stock leg gave invalid trials on this model: it refused the writing-suite and IFBench text in the filler, and copied the wrong fragment on the copy task. The run wraps the leg ([scripts/ctxspeed_robust.py](scripts/ctxspeed_robust.py)), drops those two files from the filler, marks the copy target with PASSAGE lines and asks a different essay question. It also used four trials per depth, not two. Depth, seed, decode window and timing are unchanged. All 56 trials were valid. Do not stack its numbers on the other rows as if the prompts were identical.
- **Maya 240K and 1M are one model.** They are listed apart because the window changes the speed, not because they are two models.

## Files

- [Depth-test detail for the 3090 runs](https://github.com/jbrck/local-benchmarks/blob/main/hardware/rtx-3090/test/test_context-depth-speed.md) in local-benchmarks.
- [METHOD.md](METHOD.md): how the test runs, the prompts verbatim, how a trial counts, how to reproduce it.
- [data/context-speed.csv](data/context-speed.csv): every depth for every run (decode, prefill, time to first token, retention, copy ratio).
- [data/raw/](data/raw/): the leg's result JSON for the three 3090 runs and the Flash-Next run, per-trial rows included. Qwen4's raw JSON was not archived, so its rows come from the model page.

## License

Prose and data are [CC BY 4.0](LICENSE). © 2026 Justin Brock. If you cite this work:

> Justin Brock, *Context Speed*, 2026. https://github.com/jbrck/context-speed
