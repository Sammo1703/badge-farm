"""Second helper module for the follow-up pull request."""

import re

WORD_RE = re.compile(r"[A-Za-z0-9_']+")


def word_count(text):
    return len(WORD_RE.findall(text))


def top_words(text, limit=5):
    counts = {}
    for word in WORD_RE.findall(text.lower()):
        counts[word] = counts.get(word, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:limit]
