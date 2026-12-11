# Context Speed

How fast a local model decodes as the prompt gets longer, and how long a prompt the server will take.

Every model here ran the `ctxspeed` leg of [bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery). Same seed and request shape at every depth, and only the number of tokens already in context changes. Two groups of runs (Qwen4 FITQ and Qwen4 Spellbreaker FITQ on the 3090, and the four Qwen4 FITQ runs on a 3080) used a wrapper with a different filler and prompt, flagged in their rows and the caveats. Full method: [METHOD.md](METHOD.md).

## Ranking

One table per GPU, because the GPU decides most of the number. Each table is ranked by decode tok/s at the longest prompt every model in it reached (prose task, higher is better), and leads with that column. Rank only compares rows inside a table. Click a model for its page with every depth.

Percentages are decode at that prompt over decode at the shortest prompt.

### RTX 3090 24 GB (300 W cap)

Ranked at 131K tokens, the deepest rung all twelve runs share. Nemotron's 131K rung counted 121,266 tokens (7.5% under target) and LFM2.5's counted 117,249 (10.5% under, its window is 131K), so those two numbers are a little generous.

| Rank | Model | Config | Decode @ 131K | Deepest prompt | Decode @ deepest | Quality |
|---|---|---|---|---|---|---|
| **1** | **[Qwen4-35B-A3B](pages/qwen4-35b-a3b-fitq-rtx-3090.md)** | FITQ 3.20 bpw, TensorFold, 524K window, DFlash2 drafter, modified filler | **163.1** | 516,986 | 147.2 (79%) | Strong, tool-gate fail. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-fitq.md#results-on-rtx-3090-24-gb) |
| 2 | [Qwen4-35B-A3B Spellbreaker](pages/qwen4-35b-a3b-spellbreaker-fitq-rtx-3090.md) | FITQ 3.20 bpw, TensorFold, 524K window, DFlash2 drafter, modified filler | 161.6 | 517,562 | 144.2 (72%) | Strong, uncensored, 0 of 20 harmful refused. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md) |
| 3 | [Inkling 2 Mini](pages/inkling-2-mini-fitq-rtx-3090.md) | FITQ 2.89 bpw, TensorFold, 512K window, DFlash2 drafter | 153.6 | 505,258 | 94.8 (54%) | Good coder, loops often. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md) |
| 4 | [LFM2.5-24B-A2B](pages/lfm2.5-24b-a2b-rtx-3090.md) | Q4_K_M, llama.cpp, 131K window, no drafter | 123.2 | 117,249 | 123.2 (62%) | Fast, best IFEval, weak knowledge. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/lfm2.5-24b-a2b.md) |
| 5 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) | UD-IQ3_XXS, llama.cpp, 262K window, q8_0 KV, MTP drafting | 100.4 | 230,104 | 87.9 (59%) | Speed only, no battery. [Results](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) |
| 6 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) | UD-IQ3_XXS, llama.cpp, 262K window, q8_0 KV, no drafter | 92.8 | 230,104 | 84.2 (74%) | Speed only, no battery. [Results](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) |
| 7 | [Inkling 2 Mini](pages/inkling-2-mini-maya-rtx-3090.md) | UD-Q4_K_XL, Project Maya, 240K window, drafter on | 89.4 | 237,154 | 74.6 (60%) | Good coder, tool-gate fail. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/inkling-2-mini-maya.md) |
| 8 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) | UD-IQ3_XXS, llama.cpp, 262K window, q4_0 KV, MTP drafting | 80.6 | 230,104 | 64.5 (44%) | Speed only, no battery. [Results](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) |
| 9 | [Nemotron 3.5 Bolt 74B-A9B](pages/nemotron-3.5-bolt-74b-a9b-rtx-3090.md) | IQ2_XXS, llama.cpp, 262K window, no drafter | 74.8 | 232,797 | 67.9 (80%) | Strong reasoning, tool-gate fail. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/nemotron-3.5-bolt-74b-a9b.md) |
| 10 | [Inkling 2 Mini](pages/inkling-2-mini-maya-rtx-3090.md) | UD-Q4_K_XL, Project Maya, 1M window, drafter on | 57.8 | 1,015,652 | 6.5 (7%) | Good coder, tool-gate fail. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/inkling-2-mini-maya.md) |
| 11 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) | UD-IQ3_XXS, llama.cpp, 262K window, q4_0 KV, no drafter | 54.0 | 230,104 | 38.9 (35%) | Speed only, no battery. [Results](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md) |
| 12 | [Mirai S Qwen3.8-27B](pages/mirai-s-qwen3.8-27b-rtx-3090.md) | 2.4 bpw trellis, Mirai S-ada llama.cpp, 262K window, MTP drafting | 50.5 | 243,871 | 43.0 (63%) | Best all-round, finished LiveCodeBench. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/mirai-s-qwen3-8-27b.md) |

### 1× RTX 3080 20 GB (modded, 275 W cap)

Four runs: stock and Spellbreaker Qwen4, each with and without the drafter. All four ran on one box on 2026-12-10, stock on one card and Spellbreaker on the other, at the same time. Ranked at the deepest prompt, 195K tokens, the window's top rung.

| Rank | Model | Config | Decode @ 195K | Quality |
|---|---|---|---|---|
| **1** | **[Qwen4-35B-A3B](pages/qwen4-35b-a3b-fitq-rtx-3080.md)** | FITQ 3.20 bpw, TensorFold, 196K window, DFlash2 drafter | **150.2 (80%)** | Strong, refuses harmful prompts. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-fitq.md) |
| 2 | [Qwen4-35B-A3B Spellbreaker](pages/qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md) | FITQ 3.20 bpw, TensorFold, 196K window, DFlash2 drafter | 147.8 (80%) | Strong coder, 0 of 20 harmful refused. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md) |
| 3 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-fitq-rtx-3080.md) | FITQ 3.20 bpw, TensorFold, 196K window, no drafter | 118.2 (87%) | Strong, refuses harmful prompts. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-fitq.md) |
| 4 | [Qwen4-35B-A3B Spellbreaker](pages/qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md) | FITQ 3.20 bpw, TensorFold, 196K window, no drafter | 115.6 (88%) | Strong coder, 0 of 20 harmful refused. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md) |

Translation: Spellbreaker decodes 1.3% to 4.5% slower than stock at every depth but 131K with the drafter on, and 2.2% to 2.5% slower with it off. That is inside the noise of two trials, with a small lean to stock. The drafter is worth +22% to +39%.

### 2× RTX 3080 20 GB (modded, 275 W cap)

Ranked at about 115K tokens, the deepest prompt all three runs reached. All stopped at a 131K window.

| Rank | Model | Config | Decode @ 115K | Deepest prompt | Quality |
|---|---|---|---|---|---|
| **1** | **[Qwen3.8-Flash-Next](pages/qwen3.8-flash-next-rtx-3080-pair.md)** | IQ3_XXS (GSQ-RCO), Strata 0.1.57, 131K window, DFlash2 drafter | **93.7 (86%)** | 115,606 | Strong reasoning, weak IFBench. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen3.8-flash-next-gsq-rco.md) |
| 2 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-llamacpp-rtx-3080-pair.md) | UD-Q4_K_XL, llama.cpp, 131K window, MTP drafting, layer split | 70.2 (63%) | 113,896 | Top coder, weak formatting. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md) |
| 3 | [Qwen4-35B-A3B](pages/qwen4-35b-a3b-llamacpp-rtx-3080-pair.md) | UD-Q4_K_XL, llama.cpp, 131K window, no drafter, layer split | 55.1 (54%) | 113,896 | Top coder, weak formatting. [Results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md) |

Translation: on the 3090, Qwen4 on FITQ leads at 131K (163 tok/s) and still decodes 147 tok/s (79%) at 517K, the best of the four runs that reached half a million. It did that on a modified filler, so read it as the same card and a different prompt (see the caveats). The Spellbreaker edit of the same model, on the same filler and server settings, lands within 0.2% to 4.2% of it on prose at every depth (144 tok/s at 518K). Inkling FITQ is third at 131K (154 tok/s) and holds 54% of its rate at 505K. Maya on the 1M window shows what a bigger window costs on the same card: 58 tok/s at 131K, 28 at 262K, 6.5 at 1M. Cause not confirmed. GPU memory use was about the same on both windows, so part of the cache likely spills to system RAM. On the 3080 pair, Flash-Next holds 86% out to 115K (94 tok/s) while Qwen4 on llama.cpp drops to 55 (54%), or 70 (63%) with MTP. That gap is partly the drafter. Qwen4 IQ3_XXS on the 3090 is the best MTP case at 131K, 100 tok/s against 93 without, but the gain shrinks with depth (+4% at 230K). A q4_0 cache flips that: MTP gains +66% at 230K, but from 60K up even q4_0 with MTP decodes slower than q8_0 without it (65 against 84 tok/s at 230K), so the cache costs more than the drafter returns.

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

**Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw, 524K window** ([page](pages/qwen4-35b-a3b-spellbreaker-fitq-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 517,562 | 144.2 | 2,005 | 258.6 s |
| 267,965 | 155.6 | 2,261 | 118.7 s |
| 135,538 | 161.6 | 2,446 | 55.5 s |
| 68,427 | 165.9 | 2,561 | 26.8 s |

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

**Mirai S Qwen3.8-27B, 2.4 bpw trellis, 262K window** ([page](pages/mirai-s-qwen3.8-27b-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 243,871 | 43.0 | 471 | 546.6 s |
| 133,020 | 50.5 | 683 | 194.7 s |
| 60,373 | 58.0 | 921 | 65.7 s |

**Qwen4-35B-A3B, UD-IQ3_XXS, 262K window, q8_0 KV, no drafter** ([page](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 84.2 | 2,812 | 81.9 s |
| 133,055 | 92.8 | 3,039 | 43.8 s |
| 60,342 | 101.4 | 3,193 | 18.9 s |

**Qwen4-35B-A3B, UD-IQ3_XXS, 262K window, q8_0 KV, MTP drafting** ([page](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 87.9 | 2,523 | 91.1 s |
| 133,055 | 100.4 | 2,758 | 48.3 s |
| 60,342 | 110.1 | 2,925 | 20.7 s |

**Qwen4-35B-A3B, UD-IQ3_XXS, 262K window, q4_0 KV, no drafter** ([page](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 38.9 | 2,797 | 82.3 s |
| 133,055 | 54.0 | 3,027 | 43.9 s |
| 60,342 | 75.0 | 3,166 | 19.0 s |

**Qwen4-35B-A3B, UD-IQ3_XXS, 262K window, q4_0 KV, MTP drafting** ([page](pages/qwen4-35b-a3b-iq3xxs-rtx-3090.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 64.5 | 2,527 | 91.1 s |
| 133,055 | 80.6 | 2,758 | 48.3 s |
| 60,342 | 98.3 | 2,928 | 20.6 s |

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

**Qwen4-35B-A3B, FITQ 3.20 bpw, 196K window, DFlash2 drafter** ([page](pages/qwen4-35b-a3b-fitq-rtx-3080.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 150.2 | 2,470 | 78.9 s |
| 135,377 | 146.8 | 2,578 | 52.1 s |
| 69,393 | 156.2 | 2,774 | 25.2 s |

**Qwen4-35B-A3B, FITQ 3.20 bpw, 196K window, no drafter** ([page](pages/qwen4-35b-a3b-fitq-rtx-3080.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 118.2 | 2,480 | 78.6 s |
| 135,377 | 120.4 | 2,590 | 51.8 s |
| 69,393 | 123.7 | 5,362 | 13.0 s |

**Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw, 196K window, DFlash2 drafter** ([page](pages/qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 147.8 | 2,439 | 80.0 s |
| 135,377 | 152.7 | 2,543 | 52.8 s |
| 69,393 | 149.2 | 2,742 | 25.5 s |

**Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw, 196K window, no drafter** ([page](pages/qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 115.6 | 2,452 | 79.5 s |
| 135,377 | 117.5 | 2,557 | 52.5 s |
| 69,393 | 120.8 | 5,294 | 13.2 s |

#### 2× RTX 3080 20 GB (modded, 275 W cap)

**Qwen3.8-Flash-Next, IQ3_XXS (GSQ-RCO), 131K window** ([page](pages/qwen3.8-flash-next-rtx-3080-pair.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 115,606 | 93.7 | 3,111 | 37.3 s |
| 60,344 | 99.8 | 2,957 | 20.4 s |

**Qwen4-35B-A3B, UD-Q4_K_XL, 131K window** ([page](pages/qwen4-35b-a3b-llamacpp-rtx-3080-pair.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 113,896 | 55.1 | 3,290 | 34.6 s |
| 60,342 | 70.8 | 3,455 | 17.4 s |

**Qwen4-35B-A3B, UD-Q4_K_XL, 131K window, MTP drafting** ([page](pages/qwen4-35b-a3b-llamacpp-rtx-3080-pair.md))

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 113,896 | 70.2 | 2,628 | 43.4 s |
| 60,342 | 84.6 | 2,740 | 22.0 s |

<!-- depth-tables:end -->

Prefill and time to first token are the slowest valid trial at each depth. Battery commit `3f704af` seeds every prompt by depth, so no rung reuses a cached prefix. All three GPUs' runs got their prefill this way.

## What this does and does not tell you

- **Hardware differs.** Eleven runs are one RTX 3090 at a 300 W limit. Four Qwen4 FITQ runs are one modded RTX 3080 20 GB card at 275 W. Flash-Next and the two Qwen4 llama.cpp runs are two modded RTX 3080 20 GB cards at 275 W, each on its own engine and split. The tables are split by GPU for that reason. Do not read a 3080 row against a 3090 row as a statement about the model. It is a statement about that setup.
- **Speculation flatters the drafter rows.** The three Inkling runs, the Qwen4 FITQ runs with a drafter and Flash-Next have a drafter on. The single-3080 Qwen4 FITQ runs show it directly: +22% to +39% decode on Qwen4 FITQ, same card and prompt. The MTP pairs show what a built-in drafter adds on the same card: +4% to +30% decode on the 3090 with a q8_0 cache (largest at short prompts), +13% to +66% with a q4_0 cache (largest at depth) and +8% to +27% on the 3080 pair (largest at depth). Three Qwen4 llama.cpp runs have none (UD-Q4_K_XL, and UD-IQ3_XXS on q8_0 and q4_0 caches). Mirai S and the three Qwen4 MTP runs use MTP drafting. The prose task makes the drafter's job hard, but it still gets something. Treat the gap to Qwen4 as partly the drafter.
- **The deepest prompt is a window, not a limit.** Every run stopped at the window the server was launched with. No run failed on hardware. The hardware ceiling is past every number in the table and unmeasured.
- **One run per config.** Two trials per depth (Qwen4 FITQ on the 3090 used four). The prose spread between trials is under 6% on the Inkling runs. Two is still a small sample.
- **Quality is from a different test.** The quality summary is a few words, and the link goes to the full battery results for that model in [bisoneer/local-benchmarks](https://github.com/bisoneer/local-benchmarks). `ctxspeed` itself scores nothing but speed. Scores across rows used different thinking settings, context sizes and hardware, and some carry footnotes (regraded MATH-500, capped GPQA items). Read the linked pages before ranking on quality.
- **Qwen4 FITQ used a different filler and prompt.** This covers the 3090 run and the four 3080 runs. The stock leg gave invalid trials on this model: it refused the writing-suite and IFBench text in the filler, and copied the wrong fragment on the copy task. The run wraps the leg ([scripts/ctxspeed_robust.py](scripts/ctxspeed_robust.py)), drops those two files from the filler, marks the copy target with PASSAGE lines and asks a different essay question. The 3090 run used four trials per depth, not two, and all 56 of its trials were valid. The 3080 runs used two. Depth, seed, decode window and timing are unchanged. Do not stack its numbers on the other rows as if the prompts were identical.
- **The single-3080 Qwen4 rows are paired runs, and thin.** Stock and Spellbreaker ran at the same time on the two cards of one box, on the wrapped leg, two trials per depth. They replace an earlier stock-leg run of stock Qwen4 (15 of 24 trials valid) that this page used to carry. Each run has 22 of 24 trials valid, and the 512-token point is a single trial on every run. Gaps under about 5% between stock and Spellbreaker are inside the noise of two trials. One Inkling FITQ run at 128K (no valid prose past 65K) is still left out, and a rerun on the wrapped leg would replace it.
- **Maya 240K and 1M are one model.** They are listed apart because the window changes the speed, not because they are two models.

## Files

- [pages/](pages/): one page per model and GPU, longest prompt first. Rebuilt from the CSV by [scripts/build_pages.py](scripts/build_pages.py).
- [Depth-test detail for the 3090 runs](https://github.com/bisoneer/local-benchmarks/blob/main/hardware/rtx-3090/test/test_context-depth-speed.md) in local-benchmarks.
- [METHOD.md](METHOD.md): how the test runs, the prompts verbatim, how a trial counts, how to reproduce it.
- [data/context-speed.csv](data/context-speed.csv): every depth for every run (decode, prefill, time to first token, retention, copy ratio).
- [data/raw/](data/raw/): the leg's result JSON for every ranked run, per-trial rows included.

## License

Prose and data are [CC BY 4.0](LICENSE). © 2026 bisoneer. If you cite this work:

> bisoneer, *Context Speed*, 2026. https://github.com/bisoneer/context-speed
