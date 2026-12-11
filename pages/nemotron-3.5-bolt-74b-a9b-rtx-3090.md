# Nemotron 3.5 Bolt 74B-A9B, IQ2_XXS on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 262K window: 67.9 tok/s at 232,797 tokens (80% of its shortest-prompt rate)

## 262K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 232,797 | 67.9 | 1,078 | 215.9 s |
| 121,266 | 74.8 | 1,234 | 98.3 s |
| 60,884 | 79.3 | 1,341 | 45.4 s |
| 32,084 | 81.0 | 1,383 | 24.4 s |
| 7,724 | 83.3 | 1,377 | 5.7 s |
| 504 | 84.3 | 969 | 0.5 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 59,547 | 79.2 | 1,341 | 44.4 s |
| 33,322 | 81.1 | 1,380 | 24.1 s |
| 7,572 | 83.0 | 1,377 | 5.5 s |
| 502 | 84.3 | 967 | 0.5 s |
| 0 | 0.0 | n/a | n/a |
| 0 | 0.0 | n/a | n/a |

### Setup

llama.cpp build 11670 (`b76b13379`), NVIDIA's 24 GB IQ2_XXS GGUF (22 GB), 262,144 context, flash attention on, no drafter, prompt cache off, one slot, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth.

### Notes

- The server took every rung its window allows, so 233K tokens is the window, not the limit.
- Prefill is cold at every rung.
- llama.cpp's token count missed the target depth on 8 of 12 copy trials, so those trials are dropped and the copy rows are thin. Use the prose table.

Raw result: [data/raw/nemotron-3.5-bolt-74b-a9b-262k.json](../data/raw/nemotron-3.5-bolt-74b-a9b-262k.json)

## Battery results

Tool-eval safety gate failed. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/nemotron-3.5-bolt-74b-a9b.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
