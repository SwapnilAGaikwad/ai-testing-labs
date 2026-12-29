from ailab.embeddings import hybrid_search, semantic_search

REFUND = "Refunds are accepted within 30 days."
SHIPPING = "Shipping takes 3 working days."
CODES = "Code PAY-402 means the card was declined."
CHUNKS = [REFUND, SHIPPING, CODES]

PARCEL = "Where is my parcel?"
UNKNOWN = "Who founded the company?"
BOTH = "PAY-402 parcel"

VECTORS = {
    REFUND: [1, 0, 0, 0], SHIPPING: [0, 1, 0, 0], CODES: [0, 0, 1, 0],
    PARCEL: [0.3, 0.9, 0, 0], UNKNOWN: [0, 0, 0, 1], BOTH: [0, 1, 0, 0],
}

def fake_embed(texts):
    return [VECTORS[t] for t in texts]

def test_closest_meaning_comes_first():
    assert semantic_search(PARCEL, CHUNKS, fake_embed) == [(0.95, SHIPPING), (0.32, REFUND)]

def test_floor_drops_weak_matches():
    assert semantic_search(PARCEL, CHUNKS, fake_embed, floor=0.5) == [(0.95, SHIPPING)]

def test_hybrid_keeps_a_hit_from_each_search():
    assert hybrid_search(BOTH, CHUNKS, fake_embed) == [CODES, SHIPPING]

def test_hybrid_returns_nothing_when_both_searches_do():
    assert hybrid_search(UNKNOWN, CHUNKS, fake_embed) == []
