# AgentX V8 | Anticipatory commerce with controlled early display

AgentX interprets evolving shopping requirements and retrieves products through the official counted search interface. V8 adds a principled early-display gate: a product is committed before the stream ends when nine safety conditions all pass, including constraint stability, budget-phrase completion checks and correction-cue detection. The competition entry is **submission_v8.py**.

| Evidence | V6 | V7 | V8 |
|---|---:|---:|---:|
| Public-dev correct final answers | 300/300 | 300/300 | 300/300 |
| Public-dev wrong commits | 0 | 0 | 0 |
| Mean words early | 0 | 0 | 0.59 |
| Official public-dev score | 40.00 | 40.00 | **42.7** |
| Exposed model-authored regression | 151/160 | 160/160 | 160/160 |

V8 earns earliness without any wrong-commit penalty by blocking commits when the last or second-to-last word signals an incomplete budget phrase ("within", "up", "rs.") or a multi-word correction cue initiator ("make", "change"), and by requiring no correction cue within the past five words. One counted category search per request; zero wasted searches.

~~~sh
python scripts/fetch_official_kit.py
python run_all.py
python official_kit/evaluate.py --agent submission_v8.py
~~~

[Architecture](submission/v8/ARCHITECTURE.md) · [Submission materials](submission/v8/) · [V7 benchmark report](outputs/v7/REPORT.md) · [Human validation collection](human_validation/INSTRUCTIONS.md)

V7 remains available as submission_v7.py. The early-display gate design is documented in submission_v8.py. Human validation is pending.
