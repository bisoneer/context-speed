# Qwen3.8-Flash-Next, IQ3_XXS (GSQ-RCO) on 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 131K window: 93.7 tok/s at 115,606 tokens (86% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 115,606 | 93.7 | 3,111 | 37.3 s |
| 60,344 | 99.8 | 2,957 | 20.4 s |
| 31,895 | 100.0 | 2,538 | 13.2 s |
| 7,639 | 101.6 | 1,593 | 4.7 s |
| 516 | 108.4 | 343 | 1.6 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 114,876 | 178.2 | 2,863 | 40.3 s |
| 59,082 | 164.5 | 2,894 | 20.4 s |
| 33,911 | 179.1 | 2,535 | 13.5 s |
| 8,009 | 191.7 | 1,479 | 5.7 s |
| 502 | 147.4 | 334 | 1.5 s |

### Setup

Strata 0.1.57 (CUDA 13), `iq3_xxs-128k` launch profile, IQ3_XXS (GSQ-RCO) 75.8 GB pack, 131,072 context, DFlash2 (`--spec 6`, `--draft-conf 0.35`), int8 KV with 32,768 resident, layer split auto. Runner at `local-model-battery` commit `3f704af`.

### Notes

- Two trials per depth, all valid.
- The server took every rung its window allows, so 115,606 tokens is the window, not the limit.
- Prefill and time to first token are the slowest valid trial at each depth.
- Battery commit `3f704af` seeds every prompt by depth, so no rung reuses a cached prefix.

Raw result: [data/raw/qwen3.8-flash-next-iq3xxs-131k.json](../data/raw/qwen3.8-flash-next-iq3xxs-131k.json)

## Battery results

IFBench was its weak score. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen3.8-flash-next-gsq-rco.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
