def chunk_text(text: str, max_chars: int = 12000, overlap: int = 600) -> list[str]:
    if max_chars <= overlap:
        raise ValueError("max_chars must be greater than overlap.")

    paragraphs = [paragraph.strip() for paragraph in text.split("\n") if paragraph.strip()]
    chunks: list[str] = []
    current = ""

    for paragraph in paragraphs:
        if len(paragraph) > max_chars:
            chunks.extend(_split_long_paragraph(paragraph, max_chars, overlap))
            continue

        next_chunk = f"{current}\n\n{paragraph}".strip()
        if len(next_chunk) <= max_chars:
            current = next_chunk
            continue

        if current:
            chunks.append(current)
        current = paragraph

    if current:
        chunks.append(current)

    return chunks


def _split_long_paragraph(paragraph: str, max_chars: int, overlap: int) -> list[str]:
    chunks = []
    start = 0

    while start < len(paragraph):
        end = min(start + max_chars, len(paragraph))
        chunks.append(paragraph[start:end])
        if end == len(paragraph):
            break
        start = end - overlap

    return chunks
