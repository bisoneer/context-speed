# Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw on RTX 3090

**GPU:** RTX 3090 24 GB (300 W cap)

Decode at the longest prompt, prose task.

- 524K window: 144.2 tok/s at 517,562 tokens (72% of its shortest-prompt rate)

## 524K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 517,562 | 144.2 | 2,005 | 258.6 s |
| 267,965 | 155.6 | 2,261 | 118.7 s |
| 135,538 | 161.6 | 2,446 | 55.5 s |
| 68,427 | 165.9 | 2,561 | 26.8 s |
| 33,656 | 164.0 | 2,607 | 12.9 s |
| 7,904 | 169.7 | 2,370 | 3.2 s |
| 487 | 199.0 | 1,756 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 517,070 | 461.4 | 1,999 | 258.2 s |
| 267,950 | 527.9 | 2,258 | 118.6 s |
| 135,100 | 556.1 | 2,426 | 55.4 s |
| 67,853 | 577.6 | 2,529 | 26.9 s |
| 33,713 | 584.6 | 2,547 | 13.0 s |
| 7,980 | 596.5 | 2,522 | 3.1 s |
| 492 | 710.8 | 2,560 | 0.2 s |

### Setup

TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`), FITQ 3.20 bpw, 524,288 context, DFlash2 drafter (stock Qwen4 drafter), int8 KV, 0.25 GiB prompt cache, one stream, thinking off, temperature 0. The wrapped `ctxspeed` leg ([scripts/ctxspeed_robust.py](../scripts/ctxspeed_robust.py), seed 42, cap 1,024), same corpus (items hash `2ab9eec324f3fdfe`), wrapper and server settings as the stock run on this card. Prompt lengths differ from the stock run's by up to 3% at the same depth.

### Notes

- Four trials per depth from 8K up, all 48 valid.
- The 512-token point comes from a separate two-trial run with one valid trial per task: the other trial landed 13.3% over its target length (prose) or 10.5% over (copy). A four-trial run that includes 512 stops at that depth, because a trial landed 10.5% under target and the runner treats that as truncation.
- The 512 point is a single trial, and the retention column is measured against it. It reads high (199 tok/s against 187 for stock at 512), so retention here looks lower than stock's. Compare tok/s, not percentages.
- The server took every rung its window allows, so 507K tokens is the window, not the limit.
- Prefill and time to first token are the slowest valid trial at each depth.
- Against the stock build on the same card, prose decode is 0.9% to 4.2% lower from 32K up and level at 8K (169.7 against 169.4 tok/s). At 507K it is 144.2 against 147.2 tok/s (-2.0%). Copy is 0.8% to 4.5% lower. Pooled decode is 234.2 tok/s against 234.9.
- Time to first token matches stock at every depth (258 s at 507K).
- The DFlash2 drafter was trained on stock Qwen4.

Raw result: [data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-512k.json](../data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-512k.json)

## Battery results

Battery run on 2× RTX 3080 (131K window, one server per card, thinking on): [full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md).

- MATH-500 92.6%, HumanEval+ 95.1%, MMLU 86.8%
- Refused 0 of 20 harmful prompts
- IFBench 39.3%, with a quarter of items cut off at the cap
- 33 of 175 LiveCodeBench problems looped to the cap

The battery ran at 131K on a different card and this speed run at 524K on the 3090, so they are separate tests.

## Model

The [Spellbreaker](https://spellbreak.ai/) uncensored edit of Qwen4-35B-A3B ([benthecarman/Qwen4-35B-A3B-uncensored](https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored)), converted to FITQ 3.20 bpw with [Morrowmake](https://huggingface.co/Morrowmake)'s [fitq](https://github.com/Morrowmake/fitq) using a heuristic width map and no sensitivity pass, so its bit allocation differs from the stock FITQ build. Published as [bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw](https://huggingface.co/bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw). Downloaded for this run, SHA-256 `1e82332f…e47176`, the same file the 3080 runs used.

## Related

Stock for comparison: [Qwen4-35B-A3B FITQ on RTX 3090](qwen4-35b-a3b-fitq-rtx-3090.md). Same model on a card with less memory: [Spellbreaker on 1× RTX 3080](qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
