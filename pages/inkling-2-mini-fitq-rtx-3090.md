# Inkling 2 Mini, FITQ 2.89 bpw on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 256K window: 129.1 tok/s at 253,580 tokens (70% of its shortest-prompt rate)
- 512K window: 94.8 tok/s at 505,258 tokens (54% of its shortest-prompt rate)

## 256K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 253,580 | 129.1 | 3,186 | 79.6 s |
| 133,401 | 153.3 | 4,600 | 29.0 s |
| 66,411 | 174.3 | 6,205 | 10.7 s |
| 33,138 | 177.8 | 19,437 | 2.8 s |
| 8,194 | 186.8 | 8,480 | 1.0 s |
| 529 | 185.5 | 5,338 | 0.1 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 253,492 | 228.8 | 3,189 | 79.5 s |
| 130,944 | 269.9 | 4,647 | 28.2 s |
| 65,459 | 352.5 | 6,219 | 10.5 s |
| 31,581 | 362.5 | 7,502 | 4.2 s |
| 8,012 | 349.5 | 8,346 | 1.0 s |
| 502 | 485.6 | 5,245 | 0.1 s |

### Setup

TensorFold `420bd93-sm86`, FITQ 2.89 bpw, 262,144 context, DFlash2 drafter, int8 KV.

The server took every rung its window allows, so 253K is the window, not the limit. Two trials per depth.

Raw result: [data/raw/inkling-2-mini-fitq-256k.json](../data/raw/inkling-2-mini-fitq-256k.json)

## 512K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 505,258 | 94.8 | 1,923 | 262.7 s |
| 262,188 | 131.4 | 3,121 | 84.0 s |
| 133,401 | 153.6 | 4,636 | 28.8 s |
| 66,411 | 162.6 | 6,225 | 10.7 s |
| 33,138 | 175.3 | 7,524 | 4.4 s |
| 8,194 | 184.5 | 8,582 | 1.0 s |
| 529 | 175.5 | 5,372 | 0.1 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 505,157 | 211.6 | 1,926 | 262.2 s |
| 263,294 | 224.3 | 3,108 | 84.7 s |
| 130,944 | 246.4 | 4,684 | 28.0 s |
| 65,459 | 307.4 | 6,246 | 10.5 s |
| 31,581 | 276.3 | 7,527 | 4.2 s |
| 8,012 | 289.8 | 8,719 | 0.9 s |
| 502 | 425.1 | 5,151 | 0.1 s |

### Setup

TensorFold `420bd93-sm86`, FITQ 2.89 bpw, 524,288 context, DFlash2 drafter, int8 KV, 0.25 GiB prompt cache, one stream, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth. The model takes 20.2 GiB, which leaves 1.6 GiB free at this window.

A 1,048,576 window ran out of memory on load, so 512K is the largest window that fits on this card. The server took every rung its window allows, so 505K is the window, not the limit. 27 of 28 trials were valid (the 512-token prose trial 1 ran long and was dropped).

Raw result: [data/raw/inkling-2-mini-fitq-512k.json](../data/raw/inkling-2-mini-fitq-512k.json)

## Quality

Good coder, loops often. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
