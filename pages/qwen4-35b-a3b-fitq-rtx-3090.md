# Qwen4-35B-A3B, FITQ 3.20 bpw on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 524K window: 147.2 tok/s at 516,986 tokens (79% of its shortest-prompt rate)

## 524K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 516,986 | 147.2 | 1,993 | 258.9 s |
| 268,930 | 158.6 | 2,257 | 119.2 s |
| 134,232 | 163.1 | 2,414 | 55.4 s |
| 67,993 | 171.5 | 2,522 | 26.5 s |
| 33,355 | 171.2 | 2,618 | 13.0 s |
| 8,114 | 169.4 | 2,471 | 3.3 s |
| 506 | 186.6 | 1,724 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 516,873 | 482.9 | 1,996 | 259.3 s |
| 267,463 | 535.1 | 2,240 | 119.4 s |
| 135,430 | 565.5 | 2,437 | 55.5 s |
| 67,213 | 582.5 | 2,487 | 26.7 s |
| 33,204 | 592.6 | 2,574 | 12.9 s |
| 8,263 | 601.3 | 2,598 | 3.2 s |
| 507 | 645.3 | 2,306 | 0.2 s |

### Setup

TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`), FITQ 3.20 bpw, 524,288 context, DFlash2 drafter, int8 KV, 0.25 GiB prompt cache, one stream. 13.9 GiB of weights on the GPU and a 20.5 GB embedding table in host RAM.

This run used a different filler and prompt from the stock leg, because the stock leg gave invalid trials on this model (see the README caveats and [METHOD.md](../METHOD.md)). Four trials per depth. All 56 trials were valid. The server took every rung its window allows, so 507K is the window, not the limit.

Raw result: [data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-512k.json](../data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-512k.json)

## Quality

Battery run on this card (131K window, one server, thinking on, DFlash2 drafter on): [full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-fitq.md#results-on-rtx-3090-24-gb). Strong on knowledge and code, tool-eval safety gate failed. The battery ran at 131K and this speed run at 524K, so they are separate tests. The 3080 pair battery is on the [same model page](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-fitq.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
