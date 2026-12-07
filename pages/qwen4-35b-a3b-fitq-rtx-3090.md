# Qwen4-35B-A3B, FITQ 3.20 bpw on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 524K window: 147.2 tok/s at 516,986 tokens (79% of its shortest-prompt rate)

## 524K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 516,986 | 147.2 | 79% | 2,000 | 258.5 s |
| 268,930 | 158.6 | 85% | 2,263 | 118.8 s |
| 134,232 | 163.1 | 87% | 2,435 | 55.2 s |
| 67,993 | 171.5 | 92% | 2,592 | 26.1 s |
| 33,355 | 171.2 | 92% | 2,648 | 12.6 s |
| 8,114 | 169.4 | 91% | 2,678 | 3.1 s |
| 506 | 186.6 | 100% | 1,760 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Of shortest rung | Prefill tok/s | Time to first token |
|---|---|---|---|---|
| 516,873 | 482.9 | 75% | 1,997 | 258.9 s |
| 267,463 | 535.1 | 83% | 2,250 | 119.0 s |
| 135,430 | 565.5 | 88% | 2,452 | 55.4 s |
| 67,213 | 582.5 | 90% | 2,542 | 26.4 s |
| 33,204 | 592.6 | 92% | 2,615 | 12.8 s |
| 8,263 | 601.3 | 93% | 2,698 | 3.1 s |
| 507 | 645.3 | 100% | 2,723 | 0.2 s |

### Setup

TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`), FITQ 3.20 bpw, 524,288 context, DFlash2 drafter, int8 KV, 0.25 GiB prompt cache, one stream. 13.9 GiB of weights on the GPU and a 20.5 GB embedding table in host RAM.

This run used a different filler and prompt from the stock leg, because the stock leg gave invalid trials on this model (see the README caveats and [METHOD.md](../METHOD.md)). Four trials per depth. All 56 trials were valid. The server took every rung its window allows, so 507K is the window, not the limit.

Raw result: [data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-512k.json](../data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-512k.json)

## Quality

Speed only, no battery run on this build. The scored Qwen4 results are the llama.cpp build on the 3080 pair: [Qwen4-35B-A3B UD-Q4_K_XL](https://github.com/jbrck/local-benchmarks/blob/main/models/qwen4-35b-a3b-ud-q4kxl.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
