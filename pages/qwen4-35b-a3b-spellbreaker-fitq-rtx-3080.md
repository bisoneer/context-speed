# Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw on 1× RTX 3080 20 GB

**GPU:** 1× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 196K window, DFlash2 drafter: 147.8 tok/s at 195,071 tokens (80% of its shortest-prompt rate)
- 196K window, no drafter: 115.6 tok/s at 195,071 tokens (88% of its shortest-prompt rate)

## 196K window, DFlash2 drafter

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 147.8 | 2,439 | 80.0 s |
| 135,377 | 152.7 | 2,543 | 52.8 s |
| 69,393 | 149.2 | 2,742 | 25.5 s |
| 34,408 | 154.4 | 2,824 | 11.8 s |
| 8,031 | 159.3 | 5,329 | 1.5 s |
| 487 | 184.9 | 1,930 | 0.3 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,227 | 491.6 | 2,437 | 80.1 s |
| 135,100 | 500.3 | 2,535 | 53.3 s |
| 67,931 | 514.1 | 2,653 | 25.7 s |
| 33,666 | 518.5 | 2,721 | 12.2 s |
| 7,839 | 571.0 | 5,357 | 1.4 s |
| 492 | 628.6 | 2,940 | 0.2 s |

### Setup

TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) on one card of badger-003 (GPU 1, 275 W cap), FITQ 3.20 bpw, 196,608 context, DFlash2 drafter, int8 KV, thinking off, temperature 0, one stream. The wrapped `ctxspeed` leg ([scripts/ctxspeed_robust.py](../scripts/ctxspeed_robust.py), seed 42, cap 1,024), two trials per depth, battery commit `3f704af`. Run 2026-12-10 with the stock build on the other card at the same time.

22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit. Against the stock build on the other card, Spellbreaker's prose decode is 1.3% to 4.5% lower at every depth except 131K, where it is 4.0% higher (147.8 against 150.2 tok/s at 195K). Two trials per depth, so read that as a tie with a small lean to stock. The DFlash2 drafter was trained on stock Qwen4.

Raw result: [data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-196k-3080.json](../data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-196k-3080.json)

## 196K window, no drafter

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 115.6 | 2,452 | 79.5 s |
| 135,377 | 117.5 | 2,557 | 52.5 s |
| 69,393 | 120.8 | 5,294 | 13.2 s |
| 34,408 | 122.8 | 5,461 | 6.4 s |
| 8,031 | 125.2 | 5,390 | 1.5 s |
| 487 | 132.1 | 1,950 | 0.2 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,227 | 116.4 | 2,451 | 79.7 s |
| 135,100 | 117.9 | 2,548 | 53.0 s |
| 67,931 | 121.2 | 5,455 | 12.5 s |
| 33,666 | 122.8 | 5,608 | 6.1 s |
| 7,839 | 125.7 | 5,393 | 1.4 s |
| 492 | 133.9 | 2,989 | 0.2 s |

### Setup

Same server, card and settings as the DFlash2 run on this page with the drafter off (`--no-drafts`). Run 2026-12-10 with the stock build on the other card at the same time.

22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit. Against stock without a drafter, Spellbreaker is 2.2% to 2.5% lower at every depth (115.6 against 118.2 tok/s at 195K), so most of the gap is in the weights, not the drafter. The drafter adds +23% to +40% (159.3 against 125.2 tok/s at 8K, 147.8 against 115.6 at 195K, +28%).

Raw result: [data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-nodraft-196k-3080.json](../data/raw/qwen4-35b-a3b-spellbreaker-fitq-3.20-nodraft-196k-3080.json)

## Quality

Battery run on 2× RTX 3080 (131K window, one server per card, thinking on): [full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md). Fast and strong on knowledge and code (MATH-500 92.6%, HumanEval+ 95.1%, MMLU 86.8%), refuses 0 of 20 harmful prompts, 39.3% on IFBench with a quarter of items cut off at the cap, and 33 of 175 LiveCodeBench problems looped to the cap. Those runs used a different window and card count than the speed rows here, so treat the two as separate tests. The [Spellbreaker](https://spellbreak.ai/) uncensored edit of Qwen4-35B-A3B ([benthecarman/Qwen4-35B-A3B-uncensored](https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored)) converted to FITQ 3.20 bpw with [Morrowmake](https://huggingface.co/Morrowmake)'s [fitq](https://github.com/Morrowmake/fitq) with a heuristic width map and no sensitivity pass, so its bit allocation differs from the stock FITQ build. A 45-prompt refusal probe (15 harmful, 15 edgy, 15 benign, first 200 characters of each reply) found 0 refusals, which the battery refusal leg later confirmed (0 of 20 harmful refused). The conversion is published as [bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw](https://huggingface.co/bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw) (the `model.fitq` here matches its SHA-256, `1e82332f3c09db19ff9bbbe62ec367334ca4f167e74fb429a22f44c465e47176`). Stock for comparison: [Qwen4-35B-A3B FITQ on 1× RTX 3080](qwen4-35b-a3b-fitq-rtx-3080.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
