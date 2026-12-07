# Qwen3.8-Flash-Next, IQ3_XXS (GSQ-RCO) on 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 131K window: 97.1 tok/s at 114,800 tokens (90% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 114,800 | 97.1 | 362 | 320.8 s |
| 111,342 | 95.8 | n/a | n/a |
| 106,926 | 94.8 | n/a | n/a |
| 100,528 | 95.4 | n/a | n/a |
| 86,849 | 94.5 | n/a | n/a |
| 66,650 | 97.4 | 368 | 163.8 s |
| 32,467 | 104.1 | 130 | 258.0 s |
| 7,672 | 103.3 | 68 | 111.3 s |
| 539 | 108.2 | 16 | 32.1 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 126,634 | 155.2 | 362 | 318.9 s |
| 67,782 | 187.0 | 365 | 162.0 s |
| 7,892 | 199.4 | 68 | 123.9 s |
| 503 | 187.3 | 45 | 11.1 s |

### Setup

Strata 0.1.57 (CUDA 13), `iq3_xxs-128k` launch profile, IQ3_XXS (GSQ-RCO) 75.8 GB pack, 131,072 context, DFlash2 (`--spec 6`, `--draft-conf 0.35`), int8 KV with 32,768 resident, layer split auto. Runner at `local-model-battery` commit `b9f8814`, run 2026-12-07.

One trial overshot the 131,072 window by 444 tokens and the server refused it, so the climb ended one rung early and bisected below. Depths past 66K are one trial each. Prefill and time to first token come from a second run on the same launch profile and battery commit `3f704af` (seeds include depth). Each cell is the slowest valid trial at that depth, because Strata's conversation cache answered one 65K trial at 38,897 tok/s. The rungs between 66K and 115K were bisect steps the second run did not repeat, so those cells are n/a. Prefill is slow at 512 to 32K (16 to 160 tok/s) and rises to about 365 tok/s from 60K up. Decode in the second run was about 10% lower (87.1 against 97.1 tok/s at 115K), cause unknown. The decode column keeps the first run.

Raw result: [data/raw/qwen3.8-flash-next-iq3xxs-131k.json](../data/raw/qwen3.8-flash-next-iq3xxs-131k.json)

## Quality

Strong reasoning, weak IFBench. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen3.8-flash-next-gsq-rco.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
