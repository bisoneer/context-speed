# Inkling 2 Mini, UD-Q4_K_XL on Project Maya, RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 1M window: 6.5 tok/s at 1,015,652 tokens (7% of its shortest-prompt rate)
- 240K window: 74.6 tok/s at 237,154 tokens (60% of its shortest-prompt rate)

## 1M window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 1,015,652 | 6.5 | 7% | 412 | 2,462.1 s |
| 523,547 | 15.6 | 17% | 535 | 979.2 s |
| 262,192 | 28.2 | 32% | 626 | 418.8 s |
| 133,401 | 57.8 | 65% | 692 | 192.9 s |
| 66,410 | 77.9 | 87% | 732 | 90.7 s |
| 33,139 | 83.2 | 93% | 743 | 44.6 s |
| 8,195 | 87.6 | 98% | 705 | 11.7 s |
| 531 | 89.5 | 100% | 226 | 2.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 1,017,009 | 6.2 | 7% | 412 | 2,465.8 s |
| 522,369 | 15.7 | 18% | 535 | 976.3 s |
| 263,103 | 21.7 | 24% | 626 | 420.6 s |
| 128,981 | 63.6 | 72% | 695 | 185.5 s |
| 65,459 | 77.8 | 88% | 725 | 90.3 s |
| 31,579 | 83.2 | 94% | 736 | 42.9 s |
| 7,818 | 87.2 | 98% | 742 | 10.5 s |
| 502 | 88.9 | 100% | 222 | 2.3 s |

### Setup

Project Maya v1.1.75 (`maya-ik2`), UD-Q4_K_XL, 1,048,576 context, drafter on. KV type not recorded.

Decode falls from 89.5 tok/s to 6.5 at the top. Cause not confirmed. GPU memory use was about the same as on the 240K window, so part of the cache likely spills to system RAM. Two trials per depth.

Raw result: [data/raw/inkling-2-mini-maya-1m.json](../data/raw/inkling-2-mini-maya-1m.json)

## 240K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 237,154 | 74.6 | 60% | 1,362 | 174.2 s |
| 133,401 | 89.4 | 72% | 1,637 | 81.5 s |
| 66,410 | 101.8 | 82% | 1,881 | 35.3 s |
| 33,139 | 110.3 | 89% | 2,026 | 16.4 s |
| 8,195 | 119.5 | 97% | 2,091 | 3.9 s |
| 531 | 123.6 | 100% | 1,048 | 0.5 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 237,201 | 114.2 | 60% | 1,362 | 174.1 s |
| 128,981 | 135.5 | 72% | 1,653 | 78.0 s |
| 65,459 | 166.2 | 88% | 1,876 | 34.9 s |
| 31,579 | 226.7 | 120% | 2,020 | 15.6 s |
| 7,818 | 246.7 | 130% | 2,137 | 3.7 s |
| 502 | 189.0 | 100% | 1,034 | 0.5 s |

### Setup

Project Maya v1.1.75 (`maya-ik2`), UD-Q4_K_XL, 245,760 context, drafter on. KV type not recorded.

Two trials per depth. Same model and card as the 1M run, so the gap between the two is the cost of the larger window.

Raw result: [data/raw/inkling-2-mini-maya-240k.json](../data/raw/inkling-2-mini-maya-240k.json)

## Quality

Good coder, tool-gate fail. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-maya.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
