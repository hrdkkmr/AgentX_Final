# AgentX V8 benchmark

The unchanged official evaluator awarded **42.7** on all 300 public development requests, above V7 (40.0) and the supplied baseline of 20.0. V8 returned 300/300 correct products, zero wrong commits, 0.59 mean words early and one counted search per request with zero waste. The CLI run reported 0.68 ms mean and 1.36 ms P95 per observed word. All four public subsets (plain, correction, late-constraint, Hindi-English) achieved 100% final accuracy.

## V8 early-display gate

V8 commits early when nine conditions all hold: exactly one confirmed category, at least four hard-confirmed constraints for size-bearing categories (three for size-free), no pending negation, the last two observed words outside the OPEN set (which covers incomplete budget-phrase cues and two-word correction-cue initiators), no correction cue within the past five words, no completion issues, a unique product surviving all filters, and the same signature stable for two consecutive words.

## Results by subset

| Subset | n | Accuracy | Wrong commits | Mean earliness | Score |
|---|---:|---:|---:|---:|---:|
| plain | 177 | 1.000 | 0 | 5.6% | 43.4 |
| correction | 55 | 1.000 | 0 | 2.2% | 41.3 |
| late_constraint | 50 | 1.000 | 0 | 2.5% | 41.5 |
| code_mixed | 25 | 1.000 | 0 | 5.1% | 43.1 |

## V7 → V8 comparison

| Metric | V7 | V8 |
|---|---:|---:|
| Score | 40.00 | **42.7** |
| Accuracy | 300/300 | 300/300 |
| Wrong commits | 0 | 0 |
| Mean words early | 0.00 | 0.59 |
| Oracle ceiling | 16.3% | 16.3% |
| Searches/request | 1.00 | 1.00 |
| Wasted searches | 0 | 0 |

## Wrong-commit root-cause analysis

V8 addressed five root causes identified by retrospective analysis of earlier two-word stability experiments:

| Root cause | Requests affected | Fix |
|---|---|---|
| Committed mid-budget phrase ("within Rs.") | 1 | Added `within`, `rs.` to OPEN set |
| Committed mid-budget phrase ("up to") | 1 | Added `up` to OPEN set |
| Committed one word before "I mean" correction cue | 1 | Second-to-last word OPEN check |
| Committed one word before "make that" correction cue | 1 | Added `make` to OPEN set + 2nd-to-last check |
| Committed after correction cue; replacement value not yet stable | 1 | Reject if any correction cue within last 5 words |

All five patterns were eliminated. Zero wrong commits on the full 300-request public development set.

## Reproduce

Run `python run_all.py` for organizer hashes, tests, saved-result verification and the official public-dev run on V8. Per-request results are saved to `outputs/v8/official_public_dev.jsonl`. The organizer's hidden evaluation and placement remain unknown.
