# Context Speed

How fast a local model decodes as the prompt gets longer, and how long a prompt the server will take.

Every model here ran the `ctxspeed` leg of [jbrck/local-model-battery](https://github.com/jbrck/local-model-battery). Same seed and request shape at every depth, and only the number of tokens already in context changes. One run (Qwen4 FITQ) used a wrapper with a different filler and prompt, flagged in its row and the caveats. Full method: [METHOD.md](METHOD.md).

## Ranking

One table per GPU, because the GPU decides most of the number. Each table is ranked by decode tok/s at the longest prompt every model in it reached (prose task, higher is better), and leads with that column. Rank only compares rows inside a table. Click a model for its page with every depth.

Percentages are decode at that prompt over decode at the shortest prompt.

### RTX 3090 24 GB (300 W cap)

Ranked at 131K tokens, the deepest rung all seven runs share. Nemotron's 131K rung counted 121,266 tokens (7.5% under target) and LFM2.5's counted 117,249 (10.5% under, its window is 131K), so those two numbers are a little generous.

| Rank | Model | Config | Decode @ 131K | Deepest prompt | Decode @ deepest | Quality |
|---|---|---|---|---|---|---|
| **1** | **[Qwen4-35B-A3B](pages/qwen4-35b-a3b-fitq-rtx-3090.md)** | FITQ 3.20 bpw, TensorFold, 524K window, DFlash2 drafter, modified filler | **163.1** | 516,986 | 147.2 (79%) | Speed only, no battery. [Results](pages/qwen4-35b-a3b-fitq-rtx-3090.md) |
| 2 | [Inkling 2 Mini](pages/inkling-2-mini-fitq-rtx-3090.md) | FITQ 2.89 bpw, TensorFold, 512K window, DFlash2 drafter | 153.6 | 505,258 | 94.8 (54%) | Good coder, loops often. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md) |
| 3 | [Inkling 2 Mini](pages/inkling-2-mini-fitq-rtx-3090.md) | FITQ 2.89 bpw, TensorFold, 256K window, DFlash2 drafter | 153.3 | 253,580 | 129.1 (70%) | Good coder, loops often. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md) |
| 4 | [LFM2.5-24B-A2B](pages/lfm2.5-24b-a2b-rtx-3090.md) | Q4_K_M, llama.cpp, 131K window, no drafter | 123.2 | 117,249 | 123.2 (62%) | Fast, best IFEval, weak knowledge. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/lfm2.5-24b-a2b.md) |
| 5 | [Inkling 2 Mini](pages/inkling-2-mini-maya-rtx-3090.md) | UD-Q4_K_XL, Project Maya, 240K window, drafter on | 89.4 | 237,154 | 74.6 (60%) | Good coder, tool-gate fail. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-maya.md) |
| 6 | [Nemotron 3.5 Bolt 74B-A9B](pages/nemotron-3.5-bolt-74b-a9b-rtx-3090.md) | IQ2_XXS, llama.cpp, 262K window, no drafter | 74.8 | 232,797 | 67.9 (80%) | Strong reasoning, tool-gate fail. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/nemotron-3.5-bolt-74b-a9b.md) |
| 7 | [Inkling 2 Mini](pages/inkling-2-mini-maya-rtx-3090.md) | UD-Q4_K_XL, Project Maya, 1M window, drafter on | 57.8 | 1,015,652 | 6.5 (7%) | Good coder, tool-gate fail. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-maya.md) |

### 1× RTX 3080 20 GB (modded, 275 W cap)

One run. Ranked at its deepest prompt, 173K tokens, which is the window's top rung.

| Rank | Model | Config | Decode @ 173K | Quality |
|---|---|---|---|---|
| **1** | **[Qwen4-35B-A3B](pages/qwen4-35b-a3b-fitq-rtx-3080.md)** | FITQ 3.20 bpw, TensorFold, 196K window, DFlash2 drafter | **156.3 (89%)** | Speed only, no battery. [Results](pages/qwen4-35b-a3b-fitq-rtx-3080.md) |

Read the 173K point only. The 66K and 131K medians on this run sit above its own 512-token rate, so they are unreliable (flagged † on the page).

### 2× RTX 3080 20 GB (modded, 275 W cap)

Ranked at about 115K tokens, the deepest prompt both runs reached. Both stopped at a 131K window.

| Rank | Model | Config | Decode @ 115K | Deepest prompt | Quality |
|---|---|---|---|---|---|
| **1** | **[Qwen3.8-Flash-Next](pages/qwen3.8-flash-next-rtx-3080-pair.md)** | IQ3_XXS (GSQ-RCO), Strata 0.1.57, 131K window, DFlash2 drafter | **97.1 (90%)** | 114,800 | Strong reasoning, weak IFBench. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen3.8-flash-next-gsq-rco.md) |
| 2 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-llamacpp-rtx-3080-pair.md) | UD-Q4_K_XL, llama.cpp, 131K window, no drafter, layer split | 54.8 (53%) | 114,792 | Top coder, weak formatting. [Results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md) |

Translation: on the 3090, Qwen4 on FITQ leads at 131K (163 tok/s) and is the only run that went to half a million tokens, where it still decodes 147 tok/s (79%). It did that on a modified filler, so read it as the same card and a different prompt (see the caveats). Inkling FITQ is second at 131K and holds 70% of its rate at 253K. Maya on the 1M window shows what a bigger window costs on the same card: 58 tok/s at 131K, 28 at 262K, 6.5 at 1M. Cause not confirmed. GPU memory use was about the same on both windows, so part of the cache likely spills to system RAM. On the 3080 pair, Flash-Next is nearly flat out to 115K (97 tok/s) while Qwen4 on llama.cpp drops to 55. That gap is partly the drafter, which Qwen4 does not have there.

### Depth curves, longest prompt first (prose task)

Each table is one run, prompts of 60K tokens and longer. Prompt tokens are what the server counted. Decode is the median of the valid trials. Shorter prompts are on each model's page and in [data/context-speed.csv](data/context-speed.csv).

<!-- depth-tables:start -->

#### RTX 3090 24 GB (300 W cap)

**Qwen4-35B-A3B, FITQ 3.20 bpw, 524K window** ([page](pages/qwen4-35b-a3b-fitq-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 516,986 | 147.2 | 1,993 | 258.9 s |
| 268,930 | 158.6 | 2,257 | 119.2 s |
| 134,232 | 163.1 | 2,414 | 55.4 s |
| 67,993 | 171.5 | 2,522 | 26.5 s |

**Inkling 2 Mini, FITQ 2.89 bpw, 256K window** ([page](pages/inkling-2-mini-fitq-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 253,580 | 129.1 | 3,180 | 79.8 s |
| 133,401 | 153.3 | 4,585 | 29.5 s |
| 66,411 | 174.3 | 6,157 | 11.0 s |

**Inkling 2 Mini, FITQ 2.89 bpw, 512K window** ([page](pages/inkling-2-mini-fitq-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 505,258 | 94.8 | 1,923 | 263.2 s |
| 262,188 | 131.4 | 3,114 | 84.3 s |
| 133,401 | 153.6 | 4,612 | 29.3 s |
| 66,411 | 162.6 | 6,184 | 10.9 s |

**Nemotron 3.5 Bolt 74B-A9B, IQ2_XXS, 262K window** ([page](pages/nemotron-3.5-bolt-74b-a9b-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 232,797 | 67.9 | 1,078 | 215.9 s |
| 121,266 | 74.8 | 1,234 | 98.3 s |
| 60,884 | 79.3 | 1,341 | 45.4 s |

**LFM2.5-24B-A2B, Q4_K_M, 131K window** ([page](pages/lfm2.5-24b-a2b-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 117,249 | 123.2 | 3,597 | 32.8 s |
| 60,754 | 150.7 | 4,220 | 14.4 s |

**Inkling 2 Mini, UD-Q4_K_XL, 1M window** ([page](pages/inkling-2-mini-maya-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 1,015,652 | 6.5 | 412 | 2,465.2 s |
| 523,547 | 15.6 | 535 | 979.9 s |
| 262,192 | 28.2 | 625 | 420.1 s |
| 133,401 | 57.8 | 691 | 195.2 s |
| 66,410 | 77.9 | 731 | 92.3 s |

**Inkling 2 Mini, UD-Q4_K_XL, 240K window** ([page](pages/inkling-2-mini-maya-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 237,154 | 74.6 | 1,360 | 174.6 s |
| 133,401 | 89.4 | 1,633 | 82.7 s |
| 66,410 | 101.8 | 1,876 | 36.0 s |

#### 1× RTX 3080 20 GB (modded, 275 W cap)

**Qwen4-35B-A3B, FITQ 3.20 bpw, 196K window** ([page](pages/qwen4-35b-a3b-fitq-rtx-3080.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 173,214 | 156.3 | 2,478 | 70.3 s |
| 128,258 | 234.4 † | 2,586 | 53.0 s |
| 66,652 | 261.1 † | 2,736 | 24.7 s |

#### 2× RTX 3080 20 GB (modded, 275 W cap)

**Qwen3.8-Flash-Next, IQ3_XXS (GSQ-RCO), 131K window** ([page](pages/qwen3.8-flash-next-rtx-3080-pair.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 114,800 | 97.1 | 362 | 320.8 s |
| 111,342 | 95.8 | n/a | n/a |
| 106,926 | 94.8 | n/a | n/a |
| 100,528 | 95.4 | n/a | n/a |
| 86,849 | 94.5 | n/a | n/a |
| 66,650 | 97.4 | 368 | 163.8 s |

**Qwen4-35B-A3B, UD-Q4_K_XL, 131K window** ([page](pages/qwen4-35b-a3b-llamacpp-rtx-3080-pair.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 114,792 | 54.8 | 3,290 | 34.6 s |
| 111,337 | 55.3 | n/a | n/a |
| 106,923 | 56.4 | n/a | n/a |
| 100,523 | 57.9 | n/a | n/a |
| 86,840 | 61.5 | n/a | n/a |
| 66,652 | 64.5 | 3,455 | 17.4 s |

<!-- depth-tables:end -->

Prefill and time to first token are measured cold at every rung that has a number. Each cell is the slowest valid trial at that depth, so a trial a prefix cache answered cannot inflate it. The two 3080-pair runs got theirs from a second run on battery commit `3f704af`, which seeds every prompt by depth. Their rungs between 66K and 115K were bisect steps and read n/a.

## What this does and does not tell you

- **Hardware differs.** Seven runs are one RTX 3090 at a 300 W limit. Flash-Next and Qwen4 on llama.cpp are two modded RTX 3080 20 GB cards at 275 W, each on its own engine and split. The tables are split by GPU for that reason. Do not read a 3080 row against a 3090 row as a statement about the model. It is a statement about that setup.
- **Speculation flatters the drafter rows.** The four Inkling runs, Qwen4 FITQ and Flash-Next have a drafter on. Qwen4 on llama.cpp has none. The prose task makes the drafter's job hard, but it still gets something. Treat the gap to Qwen4 as partly the drafter.
- **The deepest prompt is a window, not a limit.** Every run stopped at the window the server was launched with. On Flash-Next one trial overshot the 131,072 window by 444 tokens and the server refused it, so its climb ended one rung early and bisected below. No run failed on hardware. The hardware ceiling is past every number in the table and unmeasured.
- **One run per config.** Two trials per depth (Flash-Next's depths past 66K are one trial each, from the bisect). The prose spread between trials is under 6% on the Inkling runs. Two is still a small sample.
- **Quality is from a different test.** The quality summary is a few words, and the link goes to the full battery results for that model in [jbrck/local-benchmarks](https://github.com/jbrck/local-benchmarks). `ctxspeed` itself scores nothing but speed. Scores across rows used different thinking settings, context sizes and hardware, and some carry footnotes (regraded MATH-500, capped GPQA items). Read the linked pages before ranking on quality.
- **Qwen4 FITQ used a different filler and prompt.** The stock leg gave invalid trials on this model: it refused the writing-suite and IFBench text in the filler, and copied the wrong fragment on the copy task. The run wraps the leg ([scripts/ctxspeed_robust.py](scripts/ctxspeed_robust.py)), drops those two files from the filler, marks the copy target with PASSAGE lines and asks a different essay question. It also used four trials per depth, not two. Depth, seed, decode window and timing are unchanged. All 56 trials were valid. Do not stack its numbers on the other rows as if the prompts were identical.
- **One 3080 run is weak.** Qwen4 FITQ on 1× RTX 3080 used the stock leg, and only 15 of 24 trials were valid. Its 173K point had both trials valid. Its 66K and 131K medians are flagged. Two other single-3080 runs are left out: Inkling FITQ at 128K (no valid prose past 65K) and Qwen4 FITQ at 131K (10 of 22 valid, no prose point past 107K). A rerun on the wrapped leg would replace all three.
- **Maya 240K and 1M are one model.** They are listed apart because the window changes the speed, not because they are two models.

## Files

- [pages/](pages/): one page per model and GPU, longest prompt first. Rebuilt from the CSV by [scripts/build_pages.py](scripts/build_pages.py).
- [Depth-test detail for the 3090 runs](https://github.com/jbrck/local-benchmarks/blob/main/hardware/rtx-3090/test/test_context-depth-speed.md) in local-benchmarks.
- [METHOD.md](METHOD.md): how the test runs, the prompts verbatim, how a trial counts, how to reproduce it.
- [data/context-speed.csv](data/context-speed.csv): every depth for every run (decode, prefill, time to first token, retention, copy ratio).
- [data/raw/](data/raw/): the leg's result JSON for every ranked run, per-trial rows included.

## License

Prose and data are [CC BY 4.0](LICENSE). © 2026 Justin Brock. If you cite this work:

> Justin Brock, *Context Speed*, 2026. https://github.com/jbrck/context-speed
