from pathlib import Path
from ailab.chunking import chunk_by_heading, chunk_by_size
from ailab.prompts import FALLBACK
from ailab.rag import CHUNKS, answer
from ailab.retrieval import fuse, search

def test_size_chunks_split_a_fact():
    text = Path("data/policy.md").read_text()
    fact = "Code PAY-409 means a duplicate payment was blocked."
    assert not any(fact in c for c in chunk_by_size(text))
    assert any(fact in c for c in chunk_by_heading(text))

def test_right_chunk_comes_first():
    assert search("What does PAY-402 mean?", CHUNKS)[0][1].startswith("Error codes")

def test_unknown_topic_never_reaches_the_model():
    def must_not_run(prompt):
        raise AssertionError("model was called")
    assert answer("Who founded the company?", must_not_run)["answer"] == FALLBACK

def test_fusion_rewards_agreement():
    assert fuse(["a", "b", "c"], ["b", "d", "a"])[0] == "b"
