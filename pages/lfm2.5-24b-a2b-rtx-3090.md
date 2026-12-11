# LFM2.5-24B-A2B, Q4_K_M on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 131K window: 123.2 tok/s at 117,249 tokens (62% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 117,249 | 123.2 | 3,597 | 32.8 s |
| 60,754 | 150.7 | 4,220 | 14.4 s |
| 30,521 | 171.6 | 4,657 | 6.5 s |
| 7,708 | 187.7 | 4,961 | 1.6 s |
| 525 | 197.6 | 3,907 | 0.1 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 114,860 | 124.5 | 3,620 | 31.9 s |
| 60,067 | 151.8 | 4,222 | 14.3 s |
| 29,725 | 173.1 | 4,654 | 6.4 s |
| 7,944 | 191.6 | 4,915 | 1.7 s |
| 499 | 189.7 | 4,455 | 0.1 s |

### Setup

llama.cpp build 11670 (`b76b13379`), Q4_K_M GGUF (14.5 GB), 131,072 context (the model's native window), flash attention on, no drafter, prompt cache off, one slot, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth.

### Notes

- The server took every rung its window allows, so 117K tokens is the window, not the limit.
- Prefill is cold at every rung.
- 19 of 20 trials were valid (one 512-token copy trial missed the target length).

Raw result: [data/raw/lfm2.5-24b-a2b-131k.json](../data/raw/lfm2.5-24b-a2b-131k.json)

## Battery results

Best IFEval score in the battery. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/lfm2.5-24b-a2b.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
