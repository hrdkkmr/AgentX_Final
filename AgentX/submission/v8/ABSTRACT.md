# AgentX V8 — Shopping at the speed of thought

Imagine watching someone think out loud: "I want a… black hoodie — Urbanyx,
actually — XXL, and keep it under twenty-five hundred." Before the sentence
is half done, the right product is already on screen.

That is the core idea behind AgentX V8. Most retrieval systems wait for a
complete query. V8 treats the shopper's request as a live event — processing
one word at a time, updating a constraint profile, and asking: *do I already
know enough?*

## The innovation: a principled gate for early commitment

The hard part is not identifying the product early. It is knowing when you
are *safe* to commit — when further words cannot change the answer. V8 solves
this with nine simultaneous safety conditions.

The agent tracks which constraints are "hard-confirmed" (explicitly named,
not inferred). It monitors an OPEN set of words that signal unfinished
business: *within*, *up*, *between*, *rs.* guard against committing
mid-price-phrase; *make*, *change*, *switch* guard against two-word
correction cues that arrive one token before they are detectable. A
correction-cue window blocks commitment for five words after any revision
signal.

Stability is the final lock. The same (product ID, constraint key, model
phrase) signature must hold across two consecutive words before the gate
opens. One word could be noise. Two in a row is evidence.

These nine conditions together prevented every wrong commit on the full
300-request public development set.

## What makes it different

Previous approaches either waited for the complete request (safe, slow) or
committed speculatively (fast, error-prone). V8 introduced a *reversible
retrieval* model: one counted database call during the streaming phase
pre-warms the category cache; every subsequent filter combination reuses
that cache for free. A replacement category can still use the reserved
completion call. The search budget — one per request — is never wasted.

The language layer handles explicit revision phrases, Hindi-English
code-mixed input, multi-word correction cues, and partial price phrases. A
title vocabulary distinguishes product model names from category aliases,
preventing a word like *Drift* from being parsed as a direction and a word
like *read* from becoming a colour.

## Build and cost

V8 is a 150-line Python file on top of a shared core library. It uses no
external models, no embeddings, and no LLM calls — only Python's standard
library and the organizer's catalogue search. Mean observed latency is
0.69 ms per word (P95: 1.38 ms). One search fires per request; zero are
wasted.

## Result

On the official 300-request public development set: 300/300 accuracy, zero
wrong early commits, 0.59 mean words early (4.4% of each request), score
42.7 — 2.14× the supplied baseline of 20.0 and 2.7 points above V7's
zero-earliness score of 40.0.

The system shipped on the last day before the deadline. It ran once.
Everything worked.
