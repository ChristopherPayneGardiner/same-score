# Same Score · paired evaluation for AI agents

**The agent scored 4/12 twice. It changed every decision.**

I compared two ways of asking for a decision. The first asked for a verdict. The second asked for two intermediate judgments followed by a verdict. If I'd stopped at accuracy, the two formats would have looked interchangeable.

| What the evidence required | Cases | Direct verdict | Structured verdict | Result |
|---|---:|---|---|---|
| Reject | 4 | Check | Reject | 4 fixed |
| Check | 4 | Check | Reject | 4 lost |
| Accept | 4 | Check | Reject | 4 wrong in a different way |

The direct format **always asked for a check**. The structured format **always rejected**. Neither distinguished the cases. Each matched a different third of a balanced set.

That failure is useful: it rules out “we got better at rejecting bad options” as an adequate reason to adopt the change. We also rejected everything else.

## Reproduce the comparison

Python 3.9 or later. No packages, keys, network access or model required. From this directory:

```sh
python -B pairs.py
python -B test_pairs.py
```

| Separate example | Before → after | Fixed | Lost | Changed verdict | Wrong → different wrong |
|---|---:|---:|---:|---:|---:|
| [Threshold](examples/threshold.csv) | 4/12 → 4/12 | 4 | 4 | 12 | 4 |
| [Stable](examples/stable.csv) | 8/12 → 8/12 | 0 | 0 | 0 | 0 |
| [Assisted](examples/assisted.csv) | 8/12 → 9/12 | 1 | 0 | 2 | 1 |

**Stable** is the counterexample. A tie can also mean identical verdicts. **Assisted** shows why even an improvement needs inspection: for one case where evidence was missing, approval became rejection. The correct action was still to wait.

These are three **separate** small comparisons, not a learning curve. The two review sets used a visible instruction card versus no card. These results do not demonstrate a weight change, generalization or retention.

## Try it on your own evaluations

Put one row per distinct case in a UTF-8 CSV file. Use exact, case-sensitive decision labels. For example:

```csv
case,expected,before,after
a,WAIT,PASS,WAIT
b,FAIL,FAIL,PASS
c,WAIT,PASS,FAIL
```

Run `python -B pairs.py your-file.csv`. This example has one fix, one loss and one change between two wrong verdicts. The script rejects duplicates, blank fields, malformed rows and missing pairs within a row. **It can’t detect cases missing from the file altogether** or check that your labels are trustworthy. Reconcile against your frozen case list first.

The arithmetic is exact when each case has one correct category:

- Change in number correct = fixes − losses.
- Decisions changed = fixes + losses + changes between different wrong answers.

If more than one answer is valid, define the equivalence rule independently before scoring. Do not apply this exact-match script to free-form responses without a suitable grader.

## What the evidence supports

These CSV files reconstruct **joint counts** from archived L-Matrix evaluations. Rows are regrouped and renumbered, not original prompts or case identities. In the threshold exercise each case had two possible readings and an inclusive minimum. Both at or above it meant accept, neither meant reject, and a split meant check. Reversing the readings produced the same final verdicts. The two orders count **once**, not twice. Only the common final decision is compared here, not the extra marks.

You can reproduce the scoring and challenge its interpretation. You cannot reproduce the original model runs from these files. The cases are small, related and illustrative; no population estimate or causal claim is intended.

[How this fits into Magitek and L-Matrix](MAGITEK.md) · [The Ouroboros Principle](OUROBOROS.md)
