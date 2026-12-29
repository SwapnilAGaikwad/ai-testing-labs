import math
from functools import lru_cache
from typing import Callable
from ailab.retrieval import fuse, search

MODEL = "sentence-transformers/all-MiniLM-L6-v2"
Embed = Callable[[list[str]], list[list[float]]]

@lru_cache(maxsize=1)
def _model():
    from fastembed import TextEmbedding
    return TextEmbedding(MODEL)

def local_embed(texts: list[str]) -> list[list[float]]:
    return [vector.tolist() for vector in _model().embed(texts)]

def dense_cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    size = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / size if size else 0.0

def semantic_search(question: str, chunks: list[str], embed: Embed,
                    k: int = 2, floor: float = 0.2) -> list[tuple[float, str]]:
    q, *vectors = embed([question, *chunks])
    scored = [(dense_cosine(q, v), c) for v, c in zip(vectors, chunks)]
    ranked = sorted(scored, key=lambda x: x[0], reverse=True)[:k]
    return [(round(s, 2), c) for s, c in ranked if s >= floor]

def hybrid_search(question: str, chunks: list[str], embed: Embed, k: int = 2) -> list[str]:
    by_words = [chunk for _, chunk in search(question, chunks, k)]
    by_meaning = [chunk for _, chunk in semantic_search(question, chunks, embed, k)]
    return fuse(by_words, by_meaning)[:k]
