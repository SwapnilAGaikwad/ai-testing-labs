import math
import re
from collections import Counter

STOP = {"a", "the", "is", "do", "i", "to", "what", "how", "of", "in", "and", "for", "my"}

def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9-]+", text.lower()) if w not in STOP]

def cosine(a: Counter, b: Counter) -> float:
    dot = sum(a[w] * b[w] for w in a)
    size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return dot / size if size else 0.0

def search(question: str, chunks: list[str], k: int = 2, floor: float = 0.1):
    q = Counter(words(question))
    scored = [(cosine(q, Counter(words(c))), c) for c in chunks]
    ranked = sorted(scored, key=lambda x: x[0], reverse=True)[:k]
    return [(round(s, 2), c) for s, c in ranked if s >= floor]

def fuse(*rankings: list[str], k: int = 60) -> list[str]:
    """Reciprocal Rank Fusion: merge rankings by position, not by score."""
    points = Counter()
    for ranking in rankings:
        for rank, item in enumerate(ranking, start=1):
            points[item] += 1 / (k + rank)
    return [item for item, _ in points.most_common()]
