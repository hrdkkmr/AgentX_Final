# AgentX V8 — 3-Minute Demo Script

## Screen setup before recording
- Open `demo_v8.html` in Chrome, full-screen (F11)
- Font zoom at 100%; dark background
- Select Demo 1 "Plain request — early commit" before starting

---

## [0:00 – 0:12] Title slide / intro

> "This is AgentX V8 — an anticipatory commerce agent that reads a shopper's
> request one word at a time and commits to the right product before the
> shopper has even finished speaking."

**Screen**: demo open on tab 1, words panel blank, all constraint badges empty.

---

## [0:12 – 0:55] Demo 1 — Plain request, early commit

> "Watch what happens with a plain English request."

Click **Play** on Demo 1:

```
show me Urbanyx black hoodie XXL, below two thousand five hundred for office
```

Narrate as words appear:

> "'Urbanyx' — brand detected, badge lights up."
> "'black' — colour confirmed."
> "'hoodie' — category prefetched, one database call."
> "'XXL' — size locked. That's four hard constraints."
> "Now 'below' arrives. The agent already has a unique match —"

Product card flashes with **P0657**, **6 words before end**.

> "— it commits right here, with six words still to go.
> The price phrase and 'for office' arrive afterwards, but the product
> was already uniquely identified. Zero wrong commits."

Pause playback.

---

## [0:55 – 1:40] Demo 2 — Correction, agent waits then commits

Click **Demo 2** tab.

> "Now a harder case. The shopper changes their mind mid-sentence."

Click **Play**:

```
show me navy blue, no no, brown Urbanyx jacket size L, max 2,000 need it this week
```

Narrate:

> "'navy' — colour detected."
> "'no no' — correction cue. The agent resets. Notice the colour badge blanks."
> "'brown' — new colour confirmed."
> "Four hard constraints accumulate: brand, colour, category, size."
> "After 'max 2,000' the product is unique but V8 saw 'max' in the OPEN set —"
> "— a price phrase isn't complete yet, so it waits."
> "The price resolves. 'need' arrives — no pending signals. Commit."

Product card shows **P0788**, **3 words before end**.

> "The agent survived the correction without a wrong display, then committed
> as soon as it was safe."

---

## [1:40 – 2:05] Demo 3 — Hindi-English, commits at word 6

Click **Demo 3** tab.

> "AgentX handles code-mixed Hindi-English requests too."

Click **Play**:

```
mujhe gulabi Mehrin dress XS saadhe teen hazaar tak chahiye
```

Narrate:

> "'gulabi' — Hindi for pink. Colour badge: pink."
> "'Mehrin' — brand. 'dress' — category. 'XS' — size."
> "Four constraints. 'saadhe' — that's 'three and a half' in Hindi, the start
> of a price phrase — but the product is already uniquely identified."
> "Commit — four words before the price is even complete."

Product card shows **P0515** at ₹3,399.

---

## [2:05 – 2:30] Score comparison

> "Let's look at what this means for the score."

**Switch to a simple table on screen** — pause the demo, scroll down to show score comparison:

| | V7 | V8 |
|---|---|---|
| Score | 40.0 | **42.7** |
| Accuracy | 300/300 | 300/300 |
| Wrong commits | 0 | **0** |
| Mean words early | 0.00 | **0.59** |
| Searches/request | 1 | 1 |

> "V8 earns 2.7 more points purely from earliness — zero accuracy penalty,
> zero wasted searches. The agent commits to the right product an average
> of 0.59 words before stream end. The oracle ceiling on this dataset is
> 16.3% earliness; V8 earns 4.4%."

---

## [2:30 – 2:50] Nine-condition safety gate

> "How does it stay correct? V8 uses a nine-condition gate before any
> early commit."

Point at demo UI constraint panel:

> "One confirmed category. At least four hard constraints for size-bearing
> categories. No pending negation. The last two words must not signal an
> incomplete budget phrase or a two-word correction cue. No correction cue
> in the past five words. And the same product, same constraint key, stable
> across two consecutive words."

> "Every one of those conditions blocked a real wrong-commit scenario we
> found during testing."

---

## [2:50 – 3:00] Closing

> "AgentX V8: 300 out of 300, score 42.7, one search per request,
> zero wrong commits, positive earliness. All in Python's standard library."

**Screen**: official evaluator output visible — `SCORE 42.7`, `accuracy 1.000`,
`wrong commits 0 in 0 requests`.

> "Thank you."

---

## Recording checklist
- [ ] Screen recorded at 1080p or higher
- [ ] Browser zoom 100%, full-screen
- [ ] Demo tabs 1-2-3 shown in order
- [ ] Score table visible at 2:05 mark
- [ ] Final screen shows `official_cli.txt` output
- [ ] Total runtime ≤ 3:00
