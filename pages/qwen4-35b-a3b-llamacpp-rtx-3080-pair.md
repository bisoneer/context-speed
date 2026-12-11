# Qwen4-35B-A3B, UD-Q4_K_XL on llama.cpp, 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 131K window: 55.1 tok/s at 113,896 tokens (54% of its shortest-prompt rate)
- 131K window, MTP drafting: 70.2 tok/s at 113,896 tokens (63% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 113,896 | 55.1 | 3,290 | 34.6 s |
| 60,342 | 70.8 | 3,455 | 17.4 s |
| 31,898 | 83.8 | 3,462 | 9.7 s |
| 7,640 | 98.0 | 3,389 | 2.2 s |
| 520 | 102.7 | 1,021 | 0.5 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 59,157 | 71.1 | 3,433 | 17.2 s |
| 7,559 | 97.0 | 3,294 | 2.3 s |

### Setup

llama.cpp (`qwen4exp` architecture, commit `59b7165`), UD-Q4_K_XL, 131,072 context, no drafter, q8_0 KV, flash attention, 4 slots unified, layer split `-ts 1,1`.

### Notes

- Two trials per depth, all valid.
- The server took every rung its window allows, so 113,896 tokens is the window, not the limit.
- Prefill and time to first token are the slowest valid trial at each depth.
- Battery commit `3f704af` seeds every prompt by depth, so no rung reuses a cached prefix.

Raw result: [data/raw/qwen4-35b-a3b-131k.json](../data/raw/qwen4-35b-a3b-131k.json)

## 131K window, MTP drafting

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 113,896 | 70.2 | 2,628 | 43.4 s |
| 60,342 | 84.6 | 2,740 | 22.0 s |
| 31,898 | 94.8 | 2,783 | 12.1 s |
| 7,640 | 107.3 | 2,883 | 2.6 s |
| 520 | 110.7 | 937 | 0.6 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 59,234 | 98.6 | 2,756 | 21.5 s |
| 34,557 | 106.6 | 2,815 | 12.3 s |
| 503 | 123.6 | 1,195 | 0.4 s |

### Setup

Same server as the run above (llama.cpp commit `59b7165`, UD-Q4_K_XL, 131,072 context, q8_0 KV, flash attention, layer split `-ts 1,1`) with `--spec-type draft-mtp --spec-draft-n-max 2`. The GGUF is the 3 December file with the MTP head inside it. Battery commit `3f704af`, two trials per depth.

### Notes

- Decode gains grow with depth, from +8% at 520 tokens to +27% at 113,896 (70.2 against 55.1 tok/s).
- Mean draft acceptance was 50.6%.
- From 8K up, prefill runs 18% to 21% slower than the run above.
- The server took every rung its window allows, so 113,896 tokens is the window, not the limit.
- Prefill and time to first token are the slowest valid trial at each depth.
- Most copy-task trials missed their target length and are dropped. Three copy rungs (512, 32K, 65K) kept one valid trial each.

Raw result: [data/raw/qwen4-35b-a3b-131k-mtp.json](../data/raw/qwen4-35b-a3b-131k-mtp.json)

## Battery results

[Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
