# Inkling 2 Mini, FITQ 2.89 bpw on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 512K window: 94.8 tok/s at 505,258 tokens (54% of its shortest-prompt rate)

## 512K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 505,258 | 94.8 | 1,923 | 263.2 s |
| 262,188 | 131.4 | 3,114 | 84.3 s |
| 133,401 | 153.6 | 4,612 | 29.3 s |
| 66,411 | 162.6 | 6,184 | 10.9 s |
| 33,138 | 175.3 | 7,469 | 4.5 s |
| 8,194 | 184.5 | 8,375 | 1.0 s |
| 529 | 175.5 | 5,398 | 0.1 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 505,157 | 211.6 | 1,925 | 262.7 s |
| 263,294 | 224.3 | 3,102 | 84.9 s |
| 130,944 | 246.4 | 4,646 | 28.6 s |
| 65,459 | 307.4 | 6,210 | 10.7 s |
| 31,581 | 276.3 | 7,522 | 4.3 s |
| 8,012 | 289.8 | 8,666 | 0.9 s |
| 502 | 425.1 | 5,112 | 0.1 s |

### Setup

TensorFold `420bd93-sm86`, FITQ 2.89 bpw, 524,288 context, DFlash2 drafter, int8 KV, 0.25 GiB prompt cache, one stream, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth. The model takes 20.2 GiB, which leaves 1.6 GiB free at this window.

### Notes

- A 1,048,576 window ran out of memory on load, so 512K is the largest window that fits on this card.
- The server took every rung its window allows, so 505K tokens is the window, not the limit.
- 27 of 28 trials were valid (the 512-token prose trial 1 ran long and was dropped).

Raw result: [data/raw/inkling-2-mini-fitq-512k.json](../data/raw/inkling-2-mini-fitq-512k.json)

## Battery results

[Full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
