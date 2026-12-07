# Inkling 2 Mini, FITQ 2.89 bpw on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 256K window: 129.1 tok/s at 253,580 tokens (70% of its shortest-prompt rate)

## 256K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 253,580 | 129.1 | 70% | 3,186 | 79.6 s |
| 133,401 | 153.3 | 83% | 4,600 | 29.0 s |
| 66,411 | 174.3 | 94% | 6,205 | 10.7 s |
| 33,138 | 177.8 | 96% | 19,437 | 2.8 s |
| 8,194 | 186.8 | 101% | 8,480 | 1.0 s |
| 529 | 185.5 | 100% | 5,338 | 0.1 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 253,492 | 228.8 | 47% | 3,189 | 79.5 s |
| 130,944 | 269.9 | 56% | 4,647 | 28.2 s |
| 65,459 | 352.5 | 73% | 6,219 | 10.5 s |
| 31,581 | 362.5 | 75% | 7,502 | 4.2 s |
| 8,012 | 349.5 | 72% | 8,346 | 1.0 s |
| 502 | 485.6 | 100% | 5,245 | 0.1 s |

### Setup

TensorFold `420bd93-sm86`, FITQ 2.89 bpw, 262,144 context, DFlash2 drafter, int8 KV.

The server took every rung its window allows, so 253K is the window, not the limit. Two trials per depth.

Raw result: [data/raw/inkling-2-mini-fitq-256k.json](../data/raw/inkling-2-mini-fitq-256k.json)

## Quality

Good coder, loops often. [Full results](https://github.com/jbrck/local-benchmarks/blob/main/models/inkling-2-mini-fitq.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
