# Qwen4-35B-A3B, UD-Q4_K_XL on llama.cpp, 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 131K window: 54.8 tok/s at 114,792 tokens (53% of its shortest-prompt rate)

## 131K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 114,792 | 54.8 | 53% | n/a | n/a |
| 111,337 | 55.3 | 54% | n/a | n/a |
| 106,923 | 56.4 | 55% | n/a | n/a |
| 100,523 | 57.9 | 56% | n/a | n/a |
| 86,840 | 61.5 | 60% | n/a | n/a |
| 66,652 | 64.5 | 62% | n/a | n/a |
| 32,468 | 81.5 | 79% | n/a | n/a |
| 7,665 | 97.4 | 94% | n/a | n/a |
| 544 | 103.3 | 100% | n/a | n/a |

### Setup

llama.cpp (`qwen4exp` architecture, commit `59b7165`), UD-Q4_K_XL, 131,072 context, no drafter, q8_0 KV, flash attention, 4 slots unified, layer split `-ts 1,1`.

Two trials per depth and one past 66K, though only one of the two at 512 was valid. Prefill and time to first token are not reported, because the prefix cache answered most of each prompt past 32K.

Raw result: [data/raw/qwen4-35b-a3b-131k.json](../data/raw/qwen4-35b-a3b-131k.json)

## Quality

Top coder, weak formatting. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
