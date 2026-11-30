"""V8: controlled early commit on uniquely-identified products.

Gate logic (all must pass before committing):
  1. Exactly one category confirmed.
  2. n_hard >= 4 for size-bearing categories, >= 3 for size-free ones.
  3. No pending negation; last token is complete.
  4. Last word NOT in OPEN (words that signal an incomplete constraint).
  5. Second-to-last word NOT in OPEN (guards against 1-word lookahead for
     multi-word correction cues like 'I mean' or 'make that').
  6. No completion issues (conflicting slots, unsupported required attributes).
  7. No correction cue within the last 5 words (correction arrived but the
     replacement value may not yet be stable).
  8. Category prefetch cache present; exactly one row survives all filters.
  9. Identical (product, constraint-key, model-phrase) signature stable for
     at least STABILITY consecutive observed words.

Display is committed at most once per request. finish() still runs and its
answer is used as the official final answer; the early commit earns earliness
only if it matches the final target and no wrong commit was made.
"""
from submission_v7 import Agent as V7Agent

# Words that signal an incomplete constraint or an impending correction cue.
# A word appearing as the LAST (or second-to-last) token blocks early commit.
_OPEN = frozenset({
    # negation / correction initiators
    "not", "no", "wait", "actually", "sorry", "instead", "but", "or",
    # budget partial cues (number has not arrived yet)
    "under", "above", "budget", "and", "also", "if", "in", "from", "by",
    "oh", "plus", "with", "just", "within", "up", "between",
    "rs", "rs.", "inr", "se", "tak", "andar",
    # size partial cues
    "size", "uk", "brand",
    # multi-word correction cue initiators (1st word of a 2+-word phrase)
    "make", "on", "let", "change", "switch", "replace", "hold", "scratch",
})

_STABILITY = 2   # consecutive words the (product, constraints, model) must be unchanged


class Agent(V7Agent):
    """V7 parser with selective early commit on uniquely-identified products."""

    def __init__(self, tools, *, prepare_early=True):
        super().__init__(tools, prepare_early=prepare_early)

    def start(self, request_id):
        super().start(request_id)
        self._v8_stable = 0
        self._v8_last_sig = None
        self._v8_committed = False

    def _early_proposal(self):
        """Return product id if safe to commit early, else None."""
        pr = self.parsed
        cats = self.cons.accepted.get("category", ())

        if len(cats) != 1:
            return None
        if pr.pending_negation or not pr.last_token_complete:
            return None
        # Block on last word AND second-to-last word to catch 2-word correction
        # cue initiators ("I mean", "make that", …) one token before detection.
        words = pr.words
        if words and words[-1] in _OPEN:
            return None
        if len(words) >= 2 and words[-2] in _OPEN:
            return None
        if self._completion_issues():
            return None
        # Reject if any correction cue landed in the last 5 words; the
        # replacement value may still be settling.
        if any(c >= len(words) - 5 for c in pr.correction_cues):
            return None

        key = (("category", next(iter(cats))),)
        if key not in self.cache:
            return None

        rows = [
            row for row in self.cache[key]
            if self.matcher.matches(row, self.cons)
            and self.model_vocabulary.matches(row, self.model_phrase)
            and not any(
                self.model_vocabulary.matches(row, phrase)
                for phrase in self.excluded_models
            )
        ]

        needs_size = any(self.parser.lex.sizes_by_category.get(c) for c in cats)
        min_hard = 4 if needs_size else 3
        if len(rows) == 1 and self.cons.n_hard() >= min_hard:
            return rows[0]["id"]
        return None

    def observe(self, word):
        result = super().observe(word)

        if self._v8_committed:
            return result

        pid = self._early_proposal()
        sig = (pid, self.cons.key(), self.model_phrase)

        if sig == self._v8_last_sig and pid:
            self._v8_stable += 1
        else:
            self._v8_stable = 1 if pid else 0
        self._v8_last_sig = sig

        if self._v8_stable >= _STABILITY and pid:
            self._v8_committed = True
            result = dict(result)
            result["commit"] = pid

        return result
