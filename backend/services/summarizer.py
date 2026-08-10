from providers.gemini_provider import GeminiProvider
from services.text_chunker import chunk_text


def summarize_document(text: str) -> str:
    chunks = chunk_text(text)
    provider = GeminiProvider()

    if len(chunks) == 1:
        return provider.summarize(chunks[0])

    partial_summaries = [
        provider.summarize(chunk, context=f"Part {index + 1} of {len(chunks)}")
        for index, chunk in enumerate(chunks)
    ]

    combined_summary = "\n\n".join(partial_summaries)
    return provider.summarize(
        combined_summary,
        context="Combine these partial summaries into one clear final summary.",
    )
