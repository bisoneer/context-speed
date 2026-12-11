# Mirai S Qwen3.8-27B, 2.4 bpw trellis on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 262K window: 43.0 tok/s at 243,871 tokens (63% of its shortest-prompt rate)

## 262K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 243,871 | 43.0 | 471 | 546.6 s |
| 133,020 | 50.5 | 683 | 194.7 s |
| 60,373 | 58.0 | 921 | 65.7 s |
| 31,917 | 60.1 | 1,051 | 32.0 s |
| 7,667 | 66.3 | 1,149 | 6.7 s |
| 519 | 68.0 | 651 | 0.8 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 256,554 | 60.0 | 472 | 543.5 s |
| 131,406 | 71.4 | 686 | 191.5 s |
| 59,159 | 77.3 | 925 | 64.0 s |
| 33,225 | 84.5 | 1,049 | 31.7 s |
| 7,588 | 89.1 | 1,154 | 6.6 s |
| 487 | 92.0 | 628 | 0.8 s |

### Setup

Mirai S-ada (llama.cpp fork), 2.4 bpw trellis GGUF (about 11 GB), 262,144 context, flash attention on, q8_0 KV, MTP drafting, prompt cache off (`--no-cache-prompt -cram 0`), one slot, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth, battery commit `3f704af`.

### Notes

- The server took every rung its window allows, so 258K tokens is the window, not the limit.
- Prefill is cold at every rung.
- Prefill and time to first token are the slowest valid trial at each depth.
- All 12 prose trials were valid. Four copy trials missed the target length and are dropped.
- The copy task reads higher than prose because MTP drafting gets more from repeated text.

Raw result: [data/raw/mirai-s-qwen3.8-27b-262k.json](../data/raw/mirai-s-qwen3.8-27b-262k.json)

## Battery results

Finished LiveCodeBench. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/mirai-s-qwen3-8-27b.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
