"""Run the battery's ctxspeed leg with a filler and prompts the model will actually act on.

Why the stock leg gives invalid trials on this model (found by reading the outputs):
  1. The filler includes writing_suite_v1 and ifbench_prompts. The model refuses the whole
     request over their content (crime, abuse, jailbreak text) and stops under MIN_DECODE_TOKENS.
  2. "Copy the final 400 words of the pile" has no landmark, so the model copies a different
     fragment, answers an embedded question, or declines.
Fixes, local to this wrapper (the repo and the validity rules are untouched):
  - Filler drops those two files: MMLU, GPQA, MATH500 and HumanEval remain.
  - The copy target is the last COPY_WORDS words of the context, wrapped in PASSAGE markers
    and named in the task. It is still the end of the filler and still counts toward depth.
All other flags pass through to ctxspeed_bench.
"""
import os
import re
import sys

BATTERY = os.environ.get("LOCAL_MODEL_BATTERY", "../local-model-battery")
sys.path.insert(0, BATTERY)

import scripts.ctxspeed_bench as cs  # noqa: E402
from scripts.lib import corpus as corpus_lib  # noqa: E402

COPY_WORDS = 400
SAFE_FILES = tuple(name for name in corpus_lib.CORPUS_FILES
                   if not name.endswith(("writing_suite_v1.json", "ifbench_prompts.json")))
TASKS = {
    "prose": ("Write a long, continuous essay of at least 1200 words in plain prose, with no "
              "lists and no headings, on how the printing press changed the way knowledge "
              "spread through Europe. Do not stop early."),
    "copy": ("Copy the text between PASSAGE START and PASSAGE END exactly, word for word. "
             "Output only the copied text. Do not solve, answer or comment on it."),
}
HEAD = ("The reference material below is unrelated filler. Do not answer or discuss it.\n\n"
        "TASK: ")


def split_passage(context: str) -> tuple[str, str]:
    """The filler before the passage and the passage itself: the context's last words."""
    starts = [m.start() for m in re.finditer(r"\S+", context)]
    if len(starts) <= COPY_WORDS:
        return "", context
    cut = starts[-COPY_WORDS]
    return context[:cut], context[cut:]


def build_prompt(context: str, task: str) -> str:
    """Task before and after the filler. The copy task also marks its target passage."""
    if task == "copy":
        body, passage = split_passage(context)
        material = f"{body}\n\n=====PASSAGE START=====\n{passage}\n=====PASSAGE END====="
    else:
        material = f"=====FILLER START=====\n{context}\n=====FILLER END====="
    return f"{HEAD}{TASKS[task]}\n\n{material}\n\nREMINDER, do only this task: {TASKS[task]}"


def load_corpus(root: str, files: tuple[str, ...] = SAFE_FILES) -> list[str]:
    """The battery's corpus minus the two files whose content the model refuses over."""
    return corpus_lib.load_corpus(root, files)


cs.build_prompt = build_prompt
cs.load_corpus = load_corpus

if __name__ == "__main__":
    sys.exit(cs.main())
