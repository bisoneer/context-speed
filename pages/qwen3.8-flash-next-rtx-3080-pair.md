# Qwen3.8-Flash-Next, IQ3_XXS (GSQ-RCO) on 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 131K window: 97.1 tok/s at 114,800 tokens (90% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 114,800 | 97.1 | 90% | n/a | n/a |
| 111,342 | 95.8 | 88% | n/a | n/a |
| 106,926 | 94.8 | 88% | n/a | n/a |
| 100,528 | 95.4 | 88% | n/a | n/a |
| 86,849 | 94.5 | 87% | n/a | n/a |
| 66,650 | 97.4 | 90% | n/a | n/a |
| 32,467 | 104.1 | 96% | 2,650 | 12.3 s |
| 7,672 | 103.3 | 96% | 1,628 | 4.7 s |
| 539 | 108.2 | 100% | 362 | 1.5 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 126,634 | 155.2 | 83% | n/a | n/a |
| 67,782 | 187.0 | 100% | n/a | n/a |
| 7,892 | 199.4 | 106% | 1,616 | 4.9 s |
| 503 | 187.3 | 100% | 341 | 1.5 s |

### Setup

Strata 0.1.57 (CUDA 13), `iq3_xxs-128k` launch profile, IQ3_XXS (GSQ-RCO) 75.8 GB pack, 131,072 context, DFlash2 (`--spec 6`, `--draft-conf 0.35`), int8 KV with 32,768 resident, layer split auto. Runner at `local-model-battery` commit `b9f8814`, run 2026-12-07.

One trial overshot the 131,072 window by 444 tokens and the server refused it, so the climb ended one rung early and bisected below. Depths past 66K are one trial each. Prefill and time to first token are filled through 32K only, because a prefix cache answered the deeper prompts.

Raw result: [data/raw/qwen3.8-flash-next-iq3xxs-131k.json](../data/raw/qwen3.8-flash-next-iq3xxs-131k.json)

## Quality

Strong reasoning, weak IFBench. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen3.8-flash-next-gsq-rco.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
