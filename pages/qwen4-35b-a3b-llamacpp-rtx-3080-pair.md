# Qwen4-35B-A3B, UD-Q4_K_XL on llama.cpp, 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 131K window: 54.8 tok/s at 114,792 tokens (53% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 114,792 | 54.8 | 3,290 | 34.6 s |
| 111,337 | 55.3 | n/a | n/a |
| 106,923 | 56.4 | n/a | n/a |
| 100,523 | 57.9 | n/a | n/a |
| 86,840 | 61.5 | n/a | n/a |
| 66,652 | 64.5 | 3,455 | 17.4 s |
| 32,468 | 81.5 | 3,462 | 9.7 s |
| 7,665 | 97.4 | 3,389 | 2.2 s |
| 544 | 103.3 | 1,021 | 0.5 s |

### Setup

llama.cpp (`qwen4exp` architecture, commit `59b7165`), UD-Q4_K_XL, 131,072 context, no drafter, q8_0 KV, flash attention, 4 slots unified, layer split `-ts 1,1`.

Two trials per depth and one past 66K, though only one of the two at 512 was valid. Prefill and time to first token come from a second run on the same server launch and battery commit `3f704af` (seeds include depth). Each cell is the slowest valid trial at that depth. The second run reached 113,969 tokens, so the 114,792 row uses that rung and the 86,840 to 111,337 rows are n/a. Decode in the second run matched this one (55.1 against 54.8 tok/s at the deepest rung).

Raw result: [data/raw/qwen4-35b-a3b-131k.json](../data/raw/qwen4-35b-a3b-131k.json)

## Quality

Top coder, weak formatting. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
