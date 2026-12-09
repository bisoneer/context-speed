# Qwen4-35B-A3B, FITQ 3.20 bpw on 1× RTX 3080 20 GB

**GPU:** 1× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 196K window: 156.3 tok/s at 173,214 tokens (89% of its shortest-prompt rate)

## 196K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 173,214 | 156.3 | 2,478 | 70.3 s |
| 128,258 | 234.4 † | 2,586 | 53.0 s |
| 66,652 | 261.1 † | 2,736 | 24.7 s |
| 34,910 | 151.8 | 5,659 | 6.2 s |
| 7,503 | 168.1 | 6,065 | 1.2 s |
| 544 | 175.3 | 3,317 | 0.2 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 170,706 | 451.1 | 2,439 | 70.0 s |
| 135,171 | 175.9 | 2,515 | 53.7 s |
| 66,453 | 164.9 | 2,684 | 25.2 s |
| 504 | 231.5 | 1,980 | 0.2 s |

### Setup

TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) on one card of badger-003 (GPU 1, 275 W cap), FITQ 3.20 bpw, 196,608 context, DFlash2 drafter, int8 KV, thinking off, temperature 0, one stream. Stock `ctxspeed` leg, two trials per depth.

Only 15 of 24 trials were valid. The deepest prose point (173,214 tokens, both trials valid) is the one to read. The two mid-depth prose medians marked † read above this run's own 512-token rate (149% and 134%), which a drafter-friendly output can cause, so treat them as unreliable. The copy task has valid trials at only four depths. The server took every rung its window allows, so 189,643 is the window, not the limit. A 131K-window run on the same card is left out: 10 of 22 valid and no prose point past 107K.

Raw result: [data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-196k-3080.json](../data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-196k-3080.json)

## Quality

Speed only, no battery run on this build. The scored Qwen4 results are the llama.cpp build on the 3080 pair: [Qwen4-35B-A3B UD-Q4_K_XL](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
