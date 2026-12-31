"""Which words mean something alike, seen from the company they keep in the sections of the site."""

from __future__ import annotations

import itertools
import math
from collections import Counter, defaultdict

NEIGHBOURS = 2
NEIGHBOUR_MIN = 0.4


def together(sec_terms: list[Counter], keep: set[str]) -> dict[str, Counter]:
    """How often two terms share a section."""
    co: dict[str, Counter] = defaultdict(Counter)
    for c in sec_terms:
        for t, u in itertools.permutations([t for t in c if t in keep], 2):
            co[t][u] += 1
    return co


def unit(row: dict[str, float]) -> dict[str, float]:
    norm = math.sqrt(sum(v * v for v in row.values())) or 1.0
    return {k: v / norm for k, v in row.items()}


def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    if len(a) > len(b):
        a, b = b, a
    return sum(v * b.get(k, 0.0) for k, v in a.items())


def vectors(vocab: list[str], co: dict[str, Counter], total: int, df: Counter) -> dict[str, dict[str, float]]:
    """How much more often than by chance each term stands beside the others."""
    vec = {}
    for t in vocab:
        pmi = {u: math.log(n * total / (df[t] * df[u])) for u, n in co[t].items()}
        vec[t] = unit({u: v for u, v in pmi.items() if v > 0})
    return vec


def nearest(vec: dict[str, dict[str, float]], t: str, others: list[str]) -> list[str]:
    """The few terms whose company is most like that of this one."""
    scored = sorted((-cosine(vec[t], vec[u]), u) for u in others)
    return [u for score, u in scored if -score >= NEIGHBOUR_MIN][:NEIGHBOURS]


def words_met_twice(df: Counter) -> list[str]:
    """The terms that stand in two sections or more. A number says nothing about what a text is about."""
    return [t for t, n in df.items() if n >= 2 and not t.isdigit()]


def neighbours(sec_terms: list[Counter]) -> dict[str, list[str]]:
    """Nearest terms by cosine over PPMI vectors built from section co-occurrence."""
    df = Counter(t for c in sec_terms for t in c)
    vocab = words_met_twice(df)
    co = together(sec_terms, set(vocab))
    vec = vectors(vocab, co, len(sec_terms), df)
    near = {}
    for t in sorted(vocab):
        near[t] = nearest(vec, t, [u for u, n in co[t].items() if n >= 2])
    return {t: best for t, best in near.items() if best}
