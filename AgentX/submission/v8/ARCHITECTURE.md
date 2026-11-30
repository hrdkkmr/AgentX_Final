# AgentX V8 architecture

## Streaming interpretation

The official harness passes one word to observe(). V8 re-evaluates the observed
constraints as new words arrive. Explicit revision phrases replace older values.
Price ranges set bounds. An incidental word such as read or back cannot become
a colour solely through fuzzy matching. Title model vocabulary helps distinguish
a model from a competing category reading.

## Reversible retrieval and release

One counted category lookup during observe() pre-warms the row cache. The
runtime reuses those rows for all subsequent filter combinations within the same
category. A replacement category can still use the reserved completion call.
After the stream closes, finish() applies the full constraint set to the cache
and returns the best match.

## Early-display gate

V8 commits early when all nine conditions hold simultaneously: exactly one
category confirmed; at least four hard-confirmed values for size-bearing
categories (three for size-free); no pending negation; last token complete;
last word not in the OPEN set covering incomplete budget-phrase cues (within,
up, between, rs.) and correction-cue initiators (make, change, switch); the
second-to-last word also not in OPEN, guarding against two-word cues (I mean,
make that) one token before detection; no correction cue in the past five words;
no completion issues; and the same product, constraint key and model phrase
stable for two consecutive words.

## Measured outcome

The unchanged evaluator awarded 42.7 on public development with 300 correct
final answers, zero wrong commits, 0.59 mean words early and one counted search
per request with zero waste. Historical and model-authored data are tracked
separately. Hidden competition results and human-written validation remain
pending.