from ailab.embeddings import local_embed, semantic_search
from ailab.rag import CHUNKS
from ailab.retrieval import search

QUESTIONS = [
    "What does PAY-402 mean?",
    "Can I get my money back?",
    "How long until my parcel arrives?",
    "Who founded the company?",
]

def show(hits: list[tuple[float, str]]) -> str:
    return ", ".join(f"{chunk.splitlines()[0]} ({score})" for score, chunk in hits) or "no match"

if __name__ == "__main__":
    for question in QUESTIONS:
        print(question)
        print("  words:     ", show(search(question, CHUNKS)))
        print("  embeddings:", show(semantic_search(question, CHUNKS, local_embed)))
