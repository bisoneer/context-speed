"""Build one page per model and GPU from data/context-speed.csv.

Run from the repo root: python3 scripts/build_pages.py
Pages are written to pages/. Each page leads with the deepest prompt.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LB = "https://github.com/bisoneer/local-benchmarks/blob/main/"

GPU_3090 = "RTX 3090 24 GB (300 W cap)"
GPU_3080 = "2× RTX 3080 20 GB (modded, 275 W cap)"
GPU_3080_1 = "1× RTX 3080 20 GB (modded, 275 W cap)"

PAGES = [
    {
        "slug": "qwen4-35b-a3b-fitq-rtx-3090",
        "title": "Qwen4-35B-A3B, FITQ 3.20 bpw on RTX 3090",
        "gpu": GPU_3090,
        "quality": "Battery run on this card (131K window, one server, thinking on, DFlash2 drafter on): "
                   f"[full results]({LB}models/qwen4-35b-a3b-fitq.md#results-on-rtx-3090-24-gb). Strong on knowledge and code, "
                   "tool-eval safety gate failed. The battery ran at 131K and this speed run at 524K, so they are separate tests. "
                   f"The 3080 pair battery is on the [same model page]({LB}models/qwen4-35b-a3b-fitq.md).",
        "results": f"{LB}hardware/rtx-3090/test/test_context-depth-speed.md#results-qwen4-35b-a3b-fitq-320-bpw-tensorfold",
        "runs": [{
            "run": "qwen4-35b-a3b-fitq-3.20-dflash2-512k",
            "label": "524K window",
            "setup": "TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`), FITQ 3.20 bpw, 524,288 context, DFlash2 drafter, int8 KV, 0.25 GiB prompt cache, one stream. 13.9 GiB of weights on the GPU and a 20.5 GB embedding table in host RAM.",
            "notes": "This run used a different filler and prompt from the stock leg, because the stock leg gave invalid trials on this model (see the README caveats and [METHOD.md](../METHOD.md)). Four trials per depth. All 56 trials were valid. The server took every rung its window allows, so 507K is the window, not the limit.",
            "raw": "qwen4-35b-a3b-fitq-3.20-dflash2-512k.json",
        }],
    },
    {
        "slug": "qwen4-35b-a3b-spellbreaker-fitq-rtx-3090",
        "title": "Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw on RTX 3090",
        "gpu": GPU_3090,
        "quality": "Battery run on 2× RTX 3080 (131K window, one server per card, thinking on): [full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md). "
                   "Fast and strong on knowledge and code (MATH-500 92.6%, HumanEval+ 95.1%, MMLU 86.8%), refuses 0 of 20 harmful prompts, 39.3% on IFBench with a quarter of items cut off at the cap, and 33 of 175 LiveCodeBench problems looped to the cap. "
                   "The battery ran at 131K on a different card and this speed run at 524K on the 3090, so they are separate tests. "
                   "The [Spellbreaker](https://spellbreak.ai/) uncensored edit of Qwen4-35B-A3B "
                   "([benthecarman/Qwen4-35B-A3B-uncensored](https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored)) converted to FITQ 3.20 bpw "
                   "with [Morrowmake](https://huggingface.co/Morrowmake)'s [fitq](https://github.com/Morrowmake/fitq), published as [bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw](https://huggingface.co/bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw) (downloaded for this run, SHA-256 `1e82332f…e47176`, the same file the 3080 runs used). "
                   "Stock for comparison: [Qwen4-35B-A3B FITQ on RTX 3090](qwen4-35b-a3b-fitq-rtx-3090.md). Same model on a card with less memory: [Spellbreaker on 1× RTX 3080](qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md).",
        "runs": [{
            "run": "qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-512k",
            "label": "524K window",
            "setup": "TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`), FITQ 3.20 bpw, 524,288 context, DFlash2 drafter (stock Qwen4 drafter), int8 KV, 0.25 GiB prompt cache, one stream, thinking off, temperature 0. The wrapped `ctxspeed` leg ([scripts/ctxspeed_robust.py](../scripts/ctxspeed_robust.py), seed 42, cap 1,024), same corpus (items hash `2ab9eec324f3fdfe`), wrapper and server settings as the stock run on this card. Prompt lengths differ from the stock run's by up to 3% at the same depth. Run 2026-12-10 on badger-001.",
            "notes": "Four trials per depth from 8K up, all 48 valid. The 512-token point comes from a separate two-trial run with one valid trial per task: the other trial landed 13.3% over its target length (prose) or 10.5% over (copy), the same two prompts that fail on both Spellbreaker runs on the 3080. A four-trial run that includes 512 stops at that depth, because a trial landed 10.5% under target and the runner treats that as truncation, so the 512 point is a single trial and the retention column is measured against it. It reads high (199 tok/s against 187 for stock at 512), so retention here looks lower than stock's. Compare tok/s, not percentages. The server took every rung its window allows, so 507K is the window, not the limit. Prefill and time to first token are the slowest valid trial at each depth. Against the stock build on the same card, Spellbreaker's prose decode is 0.9% to 4.2% lower from 32K up and level at 8K (169.7 against 169.4 tok/s), and 144.2 against 147.2 tok/s at 507K (-2.0%). Copy is 0.8% to 4.5% lower. Pooled decode is 234.2 tok/s against 234.9. Time to first token matches stock at every depth (258 s at 507K). The DFlash2 drafter was trained on stock Qwen4.",
            "raw": "qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-512k.json",
        }],
    },
    {
        "slug": "inkling-2-mini-fitq-rtx-3090",
        "title": "Inkling 2 Mini, FITQ 2.89 bpw on RTX 3090",
        "gpu": GPU_3090,
        "quality": f"Good coder, loops often. [Full results]({LB}models/inkling-2-mini-fitq.md).",
        "runs": [{
            "run": "inkling-2-mini-fitq-512k",
            "label": "512K window",
            "setup": "TensorFold `420bd93-sm86`, FITQ 2.89 bpw, 524,288 context, DFlash2 drafter, int8 KV, 0.25 GiB prompt cache, one stream, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth. The model takes 20.2 GiB, which leaves 1.6 GiB free at this window.",
            "notes": "A 1,048,576 window ran out of memory on load, so 512K is the largest window that fits on this card. The server took every rung its window allows, so 505K is the window, not the limit. 27 of 28 trials were valid (the 512-token prose trial 1 ran long and was dropped).",
            "raw": "inkling-2-mini-fitq-512k.json",
        }],
    },
    {
        "slug": "nemotron-3.5-bolt-74b-a9b-rtx-3090",
        "title": "Nemotron 3.5 Bolt 74B-A9B, IQ2_XXS on RTX 3090",
        "gpu": GPU_3090,
        "quality": f"Strong reasoning, tool-gate fail. [Full results]({LB}models/nemotron-3.5-bolt-74b-a9b.md).",
        "runs": [{
            "run": "nemotron-3.5-bolt-74b-a9b-262k",
            "label": "262K window",
            "setup": "llama.cpp build 11670 (`b76b13379`), NVIDIA's 24 GB IQ2_XXS GGUF (22 GB), 262,144 context, flash attention on, no drafter, prompt cache off, one slot, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth.",
            "notes": "The server took every rung its window allows, so 233K is the window, not the limit. Prefill is cold at every rung. llama.cpp's token count missed the target depth on 8 of 12 copy trials, so those trials are dropped and the copy rows are thin. Use the prose table.",
            "raw": "nemotron-3.5-bolt-74b-a9b-262k.json",
        }],
    },
    {
        "slug": "mirai-s-qwen3.8-27b-rtx-3090",
        "title": "Mirai S Qwen3.8-27B, 2.4 bpw trellis on RTX 3090",
        "gpu": GPU_3090,
        "quality": f"Best all-round, finished LiveCodeBench. [Full results]({LB}models/mirai-s-qwen3-8-27b.md).",
        "runs": [{
            "run": "mirai-s-qwen3.8-27b-262k",
            "label": "262K window",
            "setup": "Mirai S-ada (llama.cpp fork), 2.4 bpw trellis GGUF (about 11 GB), 262,144 context, flash attention on, q8_0 KV, MTP drafting, prompt cache off (`--no-cache-prompt -cram 0`), one slot, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth, battery commit `3f704af`.",
            "notes": "The server took every rung its window allows, so 258K is the window, not the limit. Prefill is cold at every rung and each cell is the slowest valid trial. All 12 prose trials were valid. Four copy trials missed the target length and are dropped. The copy task reads higher than prose because MTP drafting gets more from repeated text.",
            "raw": "mirai-s-qwen3.8-27b-262k.json",
        }],
    },
    {
        "slug": "qwen4-35b-a3b-iq3xxs-rtx-3090",
        "title": "Qwen4-35B-A3B, UD-IQ3_XXS on llama.cpp, RTX 3090",
        "gpu": GPU_3090,
        "quality": "Speed only, no battery.",
        "runs": [{
            "run": "qwen4-35b-a3b-iq3xxs-262k-mtp-off",
            "label": "262K window, q8_0 KV, no drafter",
            "setup": "llama.cpp master build, UD-IQ3_XXS (17.2 GB model file, with the 11.5 GB n-gram table shard kept off the GPU), 262,144 context, all layers on GPU, flash attention on, q8_0 KV, one slot, prompt cache off (`--no-cache-prompt -cram 0`), reasoning off. Stock `ctxspeed` leg (seed 42, cap 1,024), battery commit `3f704af`, two trials per depth.",
            "notes": "All 12 prose trials were valid. The server took every rung its window allows, so 230,104 tokens is the window, not the limit. Prefill and time to first token are the slowest valid trial at each depth. Copy-task trials missed their target length and are dropped, except one at 32K.",
            "raw": "qwen4-35b-a3b-iq3xxs-262k-mtp-off.json",
        }, {
            "run": "qwen4-35b-a3b-iq3xxs-262k-mtp-on",
            "label": "262K window, q8_0 KV, MTP drafting",
            "setup": "Same server and flags as the run above, plus MTP drafting from a separate Q8_0 MTP GGUF (`-md ... --spec-type draft-mtp --spec-draft-n-max 2`). Battery commit `3f704af`, two trials per depth.",
            "notes": "MTP gains +4% to +30% in decode. The gain is largest at short prompts and shrinks with depth (+30% at 512 tokens, +4% at 230,104), the opposite of the 2× RTX 3080 run. The 512-token trial 2 read 177 tok/s against 119 on trial 1, so the 512 median is noisy. Prefill runs 8% to 12% slower than without MTP. Copy-task trials missed their target length and are dropped, except two at 32K and one at 65K.",
            "raw": "qwen4-35b-a3b-iq3xxs-262k-mtp-on.json",
        }, {
            "run": "qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-off",
            "label": "262K window, q4_0 KV, no drafter",
            "setup": "Same server as the first run with the KV cache set to q4_0 (`-ctk q4_0 -ctv q4_0`) instead of q8_0. Battery commit `3f704af`, two trials per depth.",
            "notes": "All 12 prose trials were valid. The smaller cache costs a lot at depth: 54.0 tok/s at 133,055 tokens against 92.8 on q8_0, and 38.9 against 84.2 at 230,104. Prefill matches q8_0 within 1%. Copy-task trials mostly missed their target length and are dropped.",
            "raw": "qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-off.json",
        }, {
            "run": "qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-on",
            "label": "262K window, q4_0 KV, MTP drafting",
            "setup": "Same as the run above plus MTP drafting from the separate Q8_0 MTP GGUF. Battery commit `3f704af`, two trials per depth.",
            "notes": "MTP gains grow with depth on the q4_0 cache, from +13% at 7,640 tokens to +66% at 230,104 (64.5 against 38.9 tok/s). From 60K tokens up, the q4_0 cache with MTP decodes slower than q8_0 without MTP (98.3 against 101.4 tok/s at 60K, 64.5 against 84.2 at 230K). Mean draft acceptance was 57%. All 12 prose trials were valid.",
            "raw": "qwen4-35b-a3b-iq3xxs-262k-q4kv-mtp-on.json",
        }],
    },
    {
        "slug": "lfm2.5-24b-a2b-rtx-3090",
        "title": "LFM2.5-24B-A2B, Q4_K_M on RTX 3090",
        "gpu": GPU_3090,
        "quality": f"Fast, best IFEval, weak knowledge. [Full results]({LB}models/lfm2.5-24b-a2b.md).",
        "runs": [{
            "run": "lfm2.5-24b-a2b-131k",
            "label": "131K window",
            "setup": "llama.cpp build 11670 (`b76b13379`), Q4_K_M GGUF (14.5 GB), 131,072 context (the model's native window), flash attention on, no drafter, prompt cache off, one slot, thinking off, temperature 0. Stock `ctxspeed` leg (seed 42, cap 1,024), two trials per depth.",
            "notes": "The server took every rung its window allows, so 117K is the window, not the limit. Prefill is cold at every rung. 19 of 20 trials were valid (one 512-token copy trial missed the target length).",
            "raw": "lfm2.5-24b-a2b-131k.json",
        }],
    },
    {
        "slug": "inkling-2-mini-maya-rtx-3090",
        "title": "Inkling 2 Mini, UD-Q4_K_XL on Project Maya, RTX 3090",
        "gpu": GPU_3090,
        "quality": f"Good coder, tool-gate fail. [Full results]({LB}models/inkling-2-mini-maya.md).",
        "runs": [
            {
                "run": "inkling-2-mini-maya-1m",
                "label": "1M window",
                "setup": "Project Maya v1.1.75 (`maya-ik2`), UD-Q4_K_XL, 1,048,576 context, drafter on. KV type not recorded.",
                "notes": "Decode falls from 89.5 tok/s to 6.5 at the top. Cause not confirmed. GPU memory use was about the same as on the 240K window, so part of the cache likely spills to system RAM. Two trials per depth.",
                "raw": "inkling-2-mini-maya-1m.json",
            },
            {
                "run": "inkling-2-mini-maya-240k",
                "label": "240K window",
                "setup": "Project Maya v1.1.75 (`maya-ik2`), UD-Q4_K_XL, 245,760 context, drafter on. KV type not recorded.",
                "notes": "Two trials per depth. Same model and card as the 1M run, so the gap between the two is the cost of the larger window.",
                "raw": "inkling-2-mini-maya-240k.json",
            },
        ],
    },
    {
        "slug": "qwen4-35b-a3b-fitq-rtx-3080",
        "title": "Qwen4-35B-A3B, FITQ 3.20 bpw on 1× RTX 3080 20 GB",
        "gpu": GPU_3080_1,
        "quality": "Battery run on 2× RTX 3080 (131K window, one server per card, thinking on): "
                   f"[full results]({LB}models/qwen4-35b-a3b-fitq.md). Strong on knowledge, code and tool use "
                   "(MATH-500 92.8%, HumanEval+ 98.8%, MMLU 85.6%, tool-eval 93 with the safety gate passed), refuses 18 of 20 harmful prompts, "
                   "36.7% on IFBench with a quarter of items cut off at the cap, and 39 of 175 LiveCodeBench problems hit the cap with no code. "
                   "That run used a different window and card count than the speed rows here, so treat the two as separate tests. "
                   "Spellbreaker edit of this checkpoint: "
                   "[Qwen4-35B-A3B Spellbreaker on 1× RTX 3080](qwen4-35b-a3b-spellbreaker-fitq-rtx-3080.md).",
        "runs": [{
            "run": "qwen4-35b-a3b-fitq-3.20-dflash2-196k-3080",
            "label": "196K window, DFlash2 drafter",
            "setup": 'TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) on one card of badger-003 (GPU 0, 275 W cap), FITQ 3.20 bpw, 196,608 context, DFlash2 drafter, int8 KV, thinking off, temperature 0, one stream. The wrapped `ctxspeed` leg ([scripts/ctxspeed_robust.py](../scripts/ctxspeed_robust.py), seed 42, cap 1,024), two trials per depth, battery commit `3f704af`. Run 2026-12-10 with the Spellbreaker build on the other card at the same time.',
            "notes": '22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit.',
            "raw": "qwen4-35b-a3b-fitq-3.20-dflash2-196k-3080.json",
        }, {
            "run": "qwen4-35b-a3b-fitq-3.20-nodraft-196k-3080",
            "label": "196K window, no drafter",
            "setup": 'Same server, card and settings as the DFlash2 run on this page with the drafter off (`--no-drafts`). Run 2026-12-10 with the Spellbreaker build on the other card at the same time.',
            "notes": '22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit. The drafter adds +22% to +39% decode on prose, most at 512 tokens and least at 131K: 165.5 against 128.4 tok/s at 8K, 150.2 against 118.2 at 195K (+27%).',
            "raw": "qwen4-35b-a3b-fitq-3.20-nodraft-196k-3080.json",
        }],
    },
    {
        "slug": "qwen4-35b-a3b-spellbreaker-fitq-rtx-3080",
        "title": "Qwen4-35B-A3B Spellbreaker, FITQ 3.20 bpw on 1× RTX 3080 20 GB",
        "gpu": GPU_3080_1,
        "quality": "Battery run on 2× RTX 3080 (131K window, one server per card, thinking on): [full results](https://github.com/bisoneer/local-benchmarks/blob/main/models/qwen4-35b-a3b-spellbreaker-fitq.md). Fast and strong on knowledge and code (MATH-500 92.6%, HumanEval+ 95.1%, MMLU 86.8%), refuses 0 of 20 harmful prompts, 39.3% on IFBench with a quarter of items cut off at the cap, and 33 of 175 LiveCodeBench problems looped to the cap. Those runs used a different window and card count than the speed rows here, so treat the two as separate tests. The [Spellbreaker](https://spellbreak.ai/) uncensored edit of Qwen4-35B-A3B "
                   "([benthecarman/Qwen4-35B-A3B-uncensored](https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored)) converted to FITQ 3.20 bpw "
                   "with [Morrowmake](https://huggingface.co/Morrowmake)'s [fitq](https://github.com/Morrowmake/fitq) "
                   "with a heuristic width map and no sensitivity pass, so its bit allocation differs from the stock FITQ build. "
                   "A 45-prompt refusal probe (15 harmful, 15 edgy, 15 benign, first 200 characters of each reply) found 0 refusals, "
                   "which the battery refusal leg later confirmed (0 of 20 harmful refused). The conversion is published as [bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw](https://huggingface.co/bisoneer/Qwen4-35B-A3B-Spellbreaker-FITQ-3.20bpw) (the `model.fitq` here matches its SHA-256, `1e82332f3c09db19ff9bbbe62ec367334ca4f167e74fb429a22f44c465e47176`). Stock for comparison: [Qwen4-35B-A3B FITQ on 1× RTX 3080](qwen4-35b-a3b-fitq-rtx-3080.md).",
        "runs": [{
            "run": "qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-196k-3080",
            "label": "196K window, DFlash2 drafter",
            "setup": 'TensorFold 1.3.10 (`tensorfold-fitq:2866350-sm86`) on one card of badger-003 (GPU 1, 275 W cap), FITQ 3.20 bpw, 196,608 context, DFlash2 drafter, int8 KV, thinking off, temperature 0, one stream. The wrapped `ctxspeed` leg ([scripts/ctxspeed_robust.py](../scripts/ctxspeed_robust.py), seed 42, cap 1,024), two trials per depth, battery commit `3f704af`. Run 2026-12-10 with the stock build on the other card at the same time.',
            "notes": "22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit. Against the stock build on the other card, Spellbreaker's prose decode is 1.3% to 4.5% lower at every depth except 131K, where it is 4.0% higher (147.8 against 150.2 tok/s at 195K). Two trials per depth, so read that as a tie with a small lean to stock. The DFlash2 drafter was trained on stock Qwen4.",
            "raw": "qwen4-35b-a3b-spellbreaker-fitq-3.20-dflash2-196k-3080.json",
        }, {
            "run": "qwen4-35b-a3b-spellbreaker-fitq-3.20-nodraft-196k-3080",
            "label": "196K window, no drafter",
            "setup": 'Same server, card and settings as the DFlash2 run on this page with the drafter off (`--no-drafts`). Run 2026-12-10 with the stock build on the other card at the same time.',
            "notes": '22 of 24 trials were valid. The two invalid ones are the same on every run here: the 512-token prose trial landed 13.3% over its target length and the 512-token copy trial 10.5% over, so the 512 point is a single trial. Prefill and time to first token are the slowest valid trial at each depth. Prefill falls from about 5,400 to about 2,800 tok/s between 8K and 32K with the drafter on, and from about 5,400 to about 2,600 between 65K and 131K with it off. Cause not confirmed. The server took every rung its window allows, so 195,071 tokens is the window, not the limit. Against stock without a drafter, Spellbreaker is 2.2% to 2.5% lower at every depth (115.6 against 118.2 tok/s at 195K), so most of the gap is in the weights, not the drafter. The drafter adds +23% to +40% (159.3 against 125.2 tok/s at 8K, 147.8 against 115.6 at 195K, +28%).',
            "raw": "qwen4-35b-a3b-spellbreaker-fitq-3.20-nodraft-196k-3080.json",
        }],
    },
    {
        "slug": "qwen3.8-flash-next-rtx-3080-pair",
        "title": "Qwen3.8-Flash-Next, IQ3_XXS (GSQ-RCO) on 2× RTX 3080 20 GB",
        "gpu": GPU_3080,
        "quality": f"Strong reasoning, weak IFBench. [Full results]({LB}models/qwen3.8-flash-next-gsq-rco.md).",
        "runs": [{
            "run": "qwen3.8-flash-next-iq3xxs-131k",
            "label": "131K window",
            "setup": "Strata 0.1.57 (CUDA 13), `iq3_xxs-128k` launch profile, IQ3_XXS (GSQ-RCO) 75.8 GB pack, 131,072 context, DFlash2 (`--spec 6`, `--draft-conf 0.35`), int8 KV with 32,768 resident, layer split auto. Runner at `local-model-battery` commit `3f704af`, run 2026-12-07.",
            "notes": "Two trials per depth, all valid. The server took every rung its window allows, so 115,606 tokens is the window, not the limit. Prefill and time to first token are the slowest valid trial at each depth. Battery commit `3f704af` seeds every prompt by depth, so no rung reuses a cached prefix.",
            "raw": "qwen3.8-flash-next-iq3xxs-131k.json",
        }],
    },
    {
        "slug": "qwen4-35b-a3b-llamacpp-rtx-3080-pair",
        "title": "Qwen4-35B-A3B, UD-Q4_K_XL on llama.cpp, 2× RTX 3080 20 GB",
        "gpu": GPU_3080,
        "quality": f"Top coder, weak formatting. [Full results]({LB}models/qwen4-35b-a3b-ud-q4kxl.md).",
        "runs": [{
            "run": "qwen4-35b-a3b-131k",
            "label": "131K window",
            "setup": "llama.cpp (`qwen4exp` architecture, commit `59b7165`), UD-Q4_K_XL, 131,072 context, no drafter, q8_0 KV, flash attention, 4 slots unified, layer split `-ts 1,1`.",
            "notes": "Two trials per depth, all valid. The server took every rung its window allows, so 113,896 tokens is the window, not the limit. Prefill and time to first token are the slowest valid trial at each depth. Battery commit `3f704af` seeds every prompt by depth, so no rung reuses a cached prefix.",
            "raw": "qwen4-35b-a3b-131k.json",
        }, {
            "run": "qwen4-35b-a3b-131k-mtp",
            "label": "131K window, MTP drafting",
            "setup": "Same server as the run above (llama.cpp commit `59b7165`, UD-Q4_K_XL, 131,072 context, q8_0 KV, flash attention, layer split `-ts 1,1`) with `--spec-type draft-mtp --spec-draft-n-max 2`. The GGUF is the 3 December file with the MTP head inside it. Battery commit `3f704af`, two trials per depth.",
            "notes": "Decode gains grow with depth, from +8% at 520 tokens to +27% at 113,896 (70.2 against 55.1 tok/s). Mean draft acceptance was 50.6%. From 8K up, prefill runs 18% to 21% slower than the run above. The server took every rung its window allows, so 113,896 tokens is the window, not the limit. Prefill and time to first token are the slowest valid trial at each depth. Most copy-task trials missed their target length and are dropped. Three copy rungs (512, 32K, 65K) kept one valid trial each.",
            "raw": "qwen4-35b-a3b-131k-mtp.json",
        }],
    },
]


def num(x):
    return float(x) if x not in ("", None) else None


def fmt(x, nd=1):
    return "n/a" if x is None else f"{x:,.{nd}f}"


def table(rows, suspect=(), min_tokens=0):
    out = ["| Prompt tokens | Decode tok/s | Prefill tok/s | Time to first token |",
           "|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: -int(r["prompt_tokens"] or 0)):
        pt = int(r["prompt_tokens"]) if r["prompt_tokens"] else None
        if pt is None or r["decode_tps"] == "" or pt < min_tokens:
            continue
        ttft = num(r["ttft_s"])
        out.append(
            f"| {pt:,} | {fmt(num(r['decode_tps']))}{' †' if pt in suspect else ''} "
            f"| {fmt(num(r['prefill_tps']), 0)} | {'n/a' if ttft is None else f'{ttft:,.1f} s'} |")
    return "\n".join(out)


LONG = 60000
START, END = "<!-- depth-tables:start -->", "<!-- depth-tables:end -->"


def readme_tables(data):
    """One long-prompt table per run, grouped by GPU, injected into README.md."""
    gpus = []
    for pg in PAGES:
        if pg["gpu"] not in gpus:
            gpus.append(pg["gpu"])
    lines = []
    for gpu in gpus:
        lines += [f"#### {gpu}", ""]
        for pg in PAGES:
            if pg["gpu"] != gpu:
                continue
            for run in pg["runs"]:
                prose = [r for r in data if r["run"] == run["run"] and r["task"] == "prose"]
                head = pg["title"].split(" on ")[0]
                lines += [f"**{head}, {run['label']}** ([page](pages/{pg['slug']}.md))", "",
                          table(prose, run.get("suspect", ()), LONG), ""]
    block = "\n".join(lines).rstrip() + "\n"
    readme = ROOT / "README.md"
    txt = readme.read_text()
    if START not in txt:
        raise SystemExit("README.md has no depth-tables markers")
    pre, rest = txt.split(START, 1)
    _, post = rest.split(END, 1)
    readme.write_text(pre + START + "\n\n" + block + "\n" + END + post)


def main():
    data = list(csv.DictReader(open(ROOT / "data" / "context-speed.csv", newline="")))
    (ROOT / "pages").mkdir(exist_ok=True)
    for pg in PAGES:
        lines = [f"# {pg['title']}", "", f"**GPU:** {pg['gpu']}", ""]
        heads = []
        for run in pg["runs"]:
            prose = [r for r in data if r["run"] == run["run"] and r["task"] == "prose" and r["decode_tps"]]
            top = max(prose, key=lambda r: int(r["prompt_tokens"]))
            heads.append(f"{run['label']}: {fmt(num(top['decode_tps']))} tok/s at {int(top['prompt_tokens']):,} tokens "
                         f"({(num(top['retention']) or 0)*100:.0f}% of its shortest-prompt rate)")
        lines += ["Decode at the longest prompt, prose task.", ""] + [f"- {h}" for h in heads] + [""]
        for run in pg["runs"]:
            lines += [f"## {run['label']}", "", "### Prose task, longest prompt first", "",
                      table([r for r in data if r["run"] == run["run"] and r["task"] == "prose"], run.get("suspect", ())), ""]
            copy = [r for r in data if r["run"] == run["run"] and r["task"] == "copy" and r["decode_tps"]]
            if copy:
                lines += ["### Copy task, longest prompt first", "",
                          "The copy task asks the model to repeat a passage from the prompt, so a drafter can lift text from context. "
                          "Its decode rate is higher than prose and is not comparable to it. Use the prose table for comparisons.", "",
                          table(copy), ""]
            lines += ["### Setup", "", run["setup"], "", run["notes"], ""]
            if run["raw"]:
                lines += [f"Raw result: [data/raw/{run['raw']}](../data/raw/{run['raw']})", ""]
        lines += ["## Quality", "", pg["quality"], ""]
        lines += ["---", "", "[Back to the ranking](../README.md) | [Test method](../METHOD.md)", ""]
        (ROOT / "pages" / f"{pg['slug']}.md").write_text("\n".join(lines))
        print("wrote", pg["slug"])
    readme_tables(data)
    print("updated README depth tables")


if __name__ == "__main__":
    main()
