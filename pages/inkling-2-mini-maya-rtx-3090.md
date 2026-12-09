# Inkling 2 Mini, UD-Q4_K_XL on Project Maya, RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 1M window: 6.5 tok/s at 1,015,652 tokens (7% of its shortest-prompt rate)
- 240K window: 74.6 tok/s at 237,154 tokens (60% of its shortest-prompt rate)

## 1M window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 1,015,652 | 6.5 | 412 | 2,465.2 s |
| 523,547 | 15.6 | 535 | 979.9 s |
| 262,192 | 28.2 | 625 | 420.1 s |
| 133,401 | 57.8 | 691 | 195.2 s |
| 66,410 | 77.9 | 731 | 92.3 s |
| 33,139 | 83.2 | 731 | 45.9 s |
| 8,195 | 87.6 | 660 | 12.8 s |
| 531 | 89.5 | 226 | 2.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 1,017,009 | 6.2 | 412 | 2,466.3 s |
| 522,369 | 15.7 | 535 | 976.3 s |
| 263,103 | 21.7 | 626 | 420.6 s |
| 128,981 | 63.6 | 695 | 185.5 s |
| 65,459 | 77.8 | 723 | 91.7 s |
| 31,579 | 83.2 | 727 | 43.1 s |
| 7,818 | 87.2 | 742 | 10.5 s |
| 502 | 88.9 | 222 | 2.3 s |

### Setup

Project Maya v1.1.75 (`maya-ik2`), UD-Q4_K_XL, 1,048,576 context, drafter on. KV type not recorded.

Decode falls from 89.5 tok/s to 6.5 at the top. Cause not confirmed. GPU memory use was about the same as on the 240K window, so part of the cache likely spills to system RAM. Two trials per depth.

Raw result: [data/raw/inkling-2-mini-maya-1m.json](../data/raw/inkling-2-mini-maya-1m.json)

## 240K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 237,154 | 74.6 | 1,360 | 174.6 s |
| 133,401 | 89.4 | 1,633 | 82.7 s |
| 66,410 | 101.8 | 1,876 | 36.0 s |
| 33,139 | 110.3 | 2,001 | 16.8 s |
| 8,195 | 119.5 | 2,017 | 4.2 s |
| 531 | 123.6 | 1,047 | 0.5 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 237,201 | 114.2 | 1,362 | 174.1 s |
| 128,981 | 135.5 | 1,653 | 78.0 s |
| 65,459 | 166.2 | 1,870 | 35.5 s |
| 31,579 | 226.7 | 2,016 | 15.9 s |
| 7,818 | 246.7 | 2,137 | 3.7 s |
| 502 | 189.0 | 1,033 | 0.5 s |

### Setup

Project Maya v1.1.75 (`maya-ik2`), UD-Q4_K_XL, 245,760 context, drafter on. KV type not recorded.

Two trials per depth. Same model and card as the 1M run, so the gap between the two is the cost of the larger window.

Raw result: [data/raw/inkling-2-mini-maya-240k.json](../data/raw/inkling-2-mini-maya-240k.json)

## Quality

Good coder, tool-gate fail. [Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/inkling-2-mini-maya.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
