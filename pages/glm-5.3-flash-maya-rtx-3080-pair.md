# GLM-5.3-Flash, Maya-S v2 IQ2_XXS on 2× RTX 3080 20 GB

**GPU:** 2× RTX 3080 20 GB (modded, 275 W cap)

Decode at the longest prompt, prose task.

- 262K window: 27.9 tok/s at 216,573 tokens (84% of its shortest-prompt rate)

## 262K window

### Prose task, longest prompt first

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 216,573 | 27.9 | 959 | 226.3 s |
| 120,171 | 28.8 | 909 | 131.6 s |
| 60,571 | 31.4 | 807 | 74.9 s |
| 30,415 | 31.9 | 791 | 38.4 s |
| 7,652 | 34.4 | 530 | 14.7 s |
| 522 | 33.4 | 137 | 4.0 s |

### Copy task, longest prompt first

The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.

| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |
|---|---|---|---|
| 216,067 | 35.0 | 975 | 221.7 s |
| 59,789 | 36.2 | 813 | 73.3 s |
| 7,946 | 35.3 | 589 | 12.8 s |
| 500 | 34.8 | 130 | 3.9 s |

### Setup

Project Maya v1.1.52 (`maya.py`, CUDA 12.6, sm_86), Maya-S v2 IQ2_XXS (three GGUF shards repacked into a Maya pack), 262,144 context, MTP drafter (`--draft mtp`), `--prefill auto`, `--expert-cache auto`, `--kv-streaming on`, `--vram-reserve-mib 2000`, layer split auto across both cards (275 W cap each). Routed experts are served from host RAM and VRAM; the engine pins free RAM for them. Thinking off, temperature 0, one stream. Runner at `local-model-battery` commit `3f704af` with `--depths 512,8192,32768,65536,131072,235000`, so the top prompt fits the window.

### Notes

- 18 of 24 trials were valid: all 12 prose and 6 of 12 copy. Five copy trials landed 8.2% to 9.8% under target length (none valid at 32K or 131K, so the copy table skips those rungs) and the second 512-token copy trial landed 26.2% over.
- The top rung is 235,000 tokens against a 262,144 window. It counted 216,573 tokens, so it is a floor, not the limit.
- Prefill rises from 137 tok/s at 512 tokens to 959 at 216,573, and time to first token grows with depth. Trials at 32K and deeper agree within 4.2% on prefill, so no rung shows a prefix-cache hit.
- Prefill and time to first token are the slowest valid trial at each depth.
- Battery commit `3f704af` seeds every prompt by depth, so no rung reuses a cached prefix.

Raw result: [data/raw/glm-5.3-flash-maya-s-v2-iq2xxs-262k.json](../data/raw/glm-5.3-flash-maya-s-v2-iq2xxs-262k.json)

## Battery results

None. Speed only.

---

[Back to the ranking](../README.md) | [Test method](../METHOD.md)
