# Qwen4-35B-A3B, UD-IQ3_XXS on llama.cpp, RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 262K window, no drafter: 84.2 tok/s at 230,104 tokens (74% of its shortest-prompt rate)
- 262K window, MTP drafting: 87.9 tok/s at 230,104 tokens (59% of its shortest-prompt rate)

## 262K window, no drafter

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 84.2 | 2,812 | 81.9 s |
| 133,055 | 92.8 | 3,039 | 43.8 s |
| 60,342 | 101.4 | 3,193 | 18.9 s |
| 31,898 | 105.8 | 3,201 | 10.5 s |
| 7,640 | 108.7 | 3,450 | 2.2 s |
| 520 | 113.9 | 1,865 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 34,557 | 105.4 | 3,197 | 10.8 s |

### Setup

llama.cpp master build, UD-IQ3_XXS (17.2 GB model file, with the 11.5 GB n-gram table shard kept off the GPU), 262,144 context, all layers on GPU, flash attention on, q8_0 KV, one slot, prompt cache off (`--no-cache-prompt -cram 0`), reasoning off. Stock `ctxspeed` leg (seed 42, cap 1,024), battery commit `3f704af`, two trials per depth.

All 12 prose trials were valid. The server took every rung its window allows, so 230,104 tokens is the window, not the limit. Prefill and time to first token are the slowest valid trial at each depth. Copy-task trials missed their target length and are dropped, except one at 32K.

Raw result: [data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-off.json](../data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-off.json)

## 262K window, MTP drafting

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 87.9 | 2,523 | 91.1 s |
| 133,055 | 100.4 | 2,758 | 48.3 s |
| 60,342 | 110.1 | 2,925 | 20.7 s |
| 31,898 | 118.0 | 2,924 | 11.5 s |
| 7,640 | 118.7 | 3,122 | 2.5 s |
| 520 | 148.3 | 1,648 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 59,234 | 128.1 | 2,922 | 20.3 s |
| 33,910 | 131.9 | 2,915 | 11.8 s |

### Setup

Same server and flags as the run above, plus MTP drafting from a separate Q8_0 MTP GGUF (`-md ... --spec-type draft-mtp --spec-draft-n-max 2`). Battery commit `3f704af`, two trials per depth.

MTP gains +4% to +30% in decode. The gain is largest at short prompts and shrinks with depth (+30% at 512 tokens, +4% at 230,104), the opposite of the 2× RTX 3080 run. The 512-token trial 2 read 177 tok/s against 119 on trial 1, so the 512 median is noisy. Prefill runs 8% to 12% slower than without MTP. Copy-task trials missed their target length and are dropped, except two at 32K and one at 65K.

Raw result: [data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-on.json](../data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-on.json)

## Quality

Speed only, no battery.

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
