# Magitek / L-Matrix

**Research question:** Which parts of an AI workflow actually help when the next job is unfamiliar?

Magitek is my local-first workshop for independent applied AI research. L-Matrix is the system under study. I use Codex to help build and investigate workflows, and local models to attempt tasks. A working tool, a visible example and a model that has learned something are three different results.

| Part | What it contributes | How I would test it |
|---|---|---|
| Model | A first decision or a proposed test | Save the first answer before feedback. |
| Tools | Calculation, inspection, retrieval | Run the same task with and without the tool. Include a tool-only baseline. |
| Memory and lessons | A prior observation that might help | Compare with a fresh context; include cases where the old rule should not apply. |
| Independent checks | A reason to accept or dispute a result | Challenge the grader with known failures and valid alternatives. |
| Research journal | A record of what changed, including rejected ideas | Retrieve the evidence for a claim, not just a confident summary of it. |

### A concrete example

A preview displays the requested edit. The saved file is missing. Does that prove the export is wrong? No: a missing observation is different from an observed mismatch. The next useful step is to inspect the file, not to declare success or start a repair.

That distinction also matters outside software. When two possible measurements lead to the same decision, asking for another measurement may add work without changing the answer. When they straddle the threshold, guessing can turn missing information into a false verdict.

### How I want to measure progress

Compare against the strongest existing workflow on the same cases with the same resource budget. Report fixes, losses, harmful approvals, unnecessary stops, time and human help. Keep assisted gains separate from unhinted transfer and later retention. An agent can challenge a grade, but its own explanation is not the deciding evidence.

These are research methods and goals, not a claim that every component is automated or that the system improves itself reliably.

[Read the measured failure](README.md) · [How I challenge the measurement](OUROBOROS.md)
