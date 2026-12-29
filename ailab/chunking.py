def chunk_by_size(text: str, size: int = 80, overlap: int = 10) -> list[str]:
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    step = size - overlap
    return [text[i:i + size] for i in range(0, len(text), step)]

def chunk_by_heading(text: str) -> list[str]:
    return [part.strip() for part in text.split("# ") if part.strip()]
