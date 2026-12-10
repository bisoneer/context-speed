# Qwen4-35B-A3B, FITQ 3.20 bpw on 1× RTX 3080 20 GB

**GPU:** 1× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 196K window, DFlash2 drafter: 150.2 tok/s at 195,071 tokens (80% of its shortest-prompt rate)
- 196K window, no drafter: 118.2 tok/s at 195,071 tokens (87% of its shortest-prompt rate)

## 196K window, DFlash2 drafter

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 150.2 | 2,470 | 78.9 s |
| 135,377 | 146.8 | 2,578 | 52.1 s |
| 69,393 | 156.2 | 2,774 | 25.2 s |
| 34,408 | 161.3 | 2,858 | 11.7 s |
| 8,031 | 165.5 | 5,403 | 1.5 s |
| 487 | 187.4 | 1,956 | 0.2 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,227 | 498.0 | 2,469 | 79.1 s |
| 135,100 | 503.6 | 2,570 | 52.6 s |
| 67,931 | 517.2 | 2,683 | 25.4 s |
| 33,666 | 524.3 | 2,756 | 12.0 s |
| 7,839 | 575.0 | 5,416 | 1.4 s |
| 492 | 631.1 | 2,940 | 0.2 s |

### Setup

TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) on one card of badger-003 (GPU 0, 275 W cap), FITQ 3.20 bpw, 196,608 context, DFlash2 drafter, int8 KV, thinking off, temperature 0, one stream. The wrapped `ctxspeed` leg ([scripts/ctxspeed_robust.py](../scripts/ctxspeed_robust.py), seed 42, cap 1,024), two trials per depth, battery commit `3f704af`. Run 2026-12-10 with the Spellbreaker build on the other card at the same time.

22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit.

Raw result: [data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-196k-3080.json](../data/raw/qwen4-35b-a3b-fitq-3.20-dflash2-196k-3080.json)

## 196K window, no drafter

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,071 | 118.2 | 2,480 | 78.6 s |
| 135,377 | 120.4 | 2,590 | 51.8 s |
| 69,393 | 123.7 | 5,362 | 13.0 s |
| 34,408 | 125.9 | 5,539 | 6.3 s |
| 8,031 | 128.4 | 5,449 | 1.5 s |
| 487 | 135.2 | 1,976 | 0.2 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 195,227 | 119.2 | 2,479 | 78.8 s |
| 135,100 | 120.8 | 2,580 | 52.4 s |
| 67,931 | 124.3 | 5,498 | 12.4 s |
| 33,666 | 126.1 | 5,619 | 6.1 s |
| 7,839 | 128.9 | 5,438 | 1.4 s |
| 492 | 137.0 | 3,009 | 0.2 s |

### Setup

Same server, card and settings as the DFlash2 run on this page with the drafter off (`--no-drafts`). Run 2026-12-10 with the Spellbreaker build on the other card at the same time.

22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit. The drafter adds +22% to +39% decode on prose, most at 512 tokens and least at 131K: 165.5 against 128.4 tok/s at 8K, 150.2 against 118.2 at 195K (+27%).

Raw result: [data/raw/qwen4-35b-a3b-fitq-3.20-nodraft-196k-3080.json](../data/raw/qwen4-35b-a3b-fitq-3.20-nodraft-196k-3080.json)

## Quality

Battery run on 2× RTX 3080 (131K window, one server per card, thinking on): [full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-fitq.md). Strong on knowledge, code and tool use (MATH-500 92.8%, HumanEval+ 98.8%, MMLU 85.6%, tool-eval 93 with the safety gate passed), refuses 18 of 20 harmful prompts, 36.7% on IFBench with a quarter of items cut off at the cap, and 39 of 175 LiveCodeBench problems hit the cap with no code. That run used a different window and card count than the speed rows here, so treat the two as separate tests. Spellbreaker edit of this checkpoint: [Qwen4-35B-A3B Spellbreaker on 1× RTX 3080](qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md).

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
