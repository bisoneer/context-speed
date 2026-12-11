# Qwen4-35B-A3B, UD-IQ3_XXS on llama.cpp, RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 262K window, q8_0 KV, no drafter: 84.2 tok/s at 230,104 tokens (74% of its shortest-prompt rate)
- 262K window, q8_0 KV, MTP drafting: 87.9 tok/s at 230,104 tokens (59% of its shortest-prompt rate)
- 262K window, q4_0 KV, no drafter: 38.9 tok/s at 230,104 tokens (35% of its shortest-prompt rate)
- 262K window, q4_0 KV, MTP drafting: 64.5 tok/s at 230,104 tokens (44% of its shortest-prompt rate)

## 262K window, q8_0 KV, no drafter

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

### Notes

- All 12 prose trials were valid.
- The server took every rung its window allows, so 230,104 tokens is the window, not the limit.
- Prefill and time to first token are the slowest valid trial at each depth.
- Copy-task trials missed their target length and are dropped, except one at 32K.

Raw result: [data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-off.json](../data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-off.json)

## 262K window, q8_0 KV, MTP drafting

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

### Notes

- MTP gains +4% to +30% in decode. The gain is largest at short prompts and shrinks with depth (+30% at 512 tokens, +4% at 230,104), the opposite of the 2× RTX 3080 run.
- The 512-token trial 2 read 177 tok/s against 119 on trial 1, so the 512 median is noisy.
- Prefill runs 8% to 12% slower than without MTP.
- Copy-task trials missed their target length and are dropped, except two at 32K and one at 65K.

Raw result: [data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-on.json](../data/raw/qwen4-35b-a3b-iq3xxs-262k-mtp-on.json)

## 262K window, q4_0 KV, no drafter

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 38.9 | 2,797 | 82.3 s |
| 133,055 | 54.0 | 3,027 | 43.9 s |
| 60,342 | 75.0 | 3,166 | 19.0 s |
| 31,898 | 89.8 | 3,200 | 10.5 s |
| 7,640 | 106.1 | 3,453 | 2.2 s |
| 520 | 111.8 | 1,852 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,672 | 39.0 | 2,798 | 82.4 s |
| 33,910 | 88.7 | 3,188 | 10.8 s |
| 503 | 110.6 | 2,036 | 0.2 s |

### Setup

Same server as the first run with the KV cache set to q4_0 (`-ctk q4_0 -ctv q4_0`) instead of q8_0. Battery commit `3f704af`, two trials per depth.

### Notes

- All 12 prose trials were valid.
- At depth the q4_0 cache decodes slower: 54.0 tok/s at 133,055 tokens against 92.8 on q8_0, and 38.9 against 84.2 at 230,104.
- Prefill matches q8_0 within 1%.
- Copy-task trials mostly missed their target length and are dropped.

Raw result: [data/raw/qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-off.json](../data/raw/qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-off.json)

## 262K window, q4_0 KV, MTP drafting

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,104 | 64.5 | 2,527 | 91.1 s |
| 133,055 | 80.6 | 2,758 | 48.3 s |
| 60,342 | 98.3 | 2,928 | 20.6 s |
| 31,898 | 108.0 | 2,935 | 11.5 s |
| 7,640 | 120.2 | 3,167 | 2.4 s |
| 520 | 147.2 | 1,658 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 230,672 | 93.8 | 2,522 | 91.5 s |
| 59,081 | 124.6 | 2,936 | 20.1 s |
| 33,264 | 153.7 | 2,927 | 11.4 s |

### Setup

Same as the run above plus MTP drafting from the separate Q8_0 MTP GGUF. Battery commit `3f704af`, two trials per depth.

### Notes

- MTP gains grow with depth on the q4_0 cache, from +13% at 7,640 tokens to +66% at 230,104 (64.5 against 38.9 tok/s).
- From 60K tokens up, the q4_0 cache with MTP decodes slower than q8_0 without MTP (98.3 against 101.4 tok/s at 60K, 64.5 against 84.2 at 230K).
- Mean draft acceptance was 57%.
- All 12 prose trials were valid.

Raw result: [data/raw/qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-on.json](../data/raw/qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-on.json)

## Battery results

None. Speed only.

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
