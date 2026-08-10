import os

from dotenv import load_dotenv
from langchain.agents import create_agent


load_dotenv()


class GeminiProvider:
    def __init__(self) -> None:
        self.model = os.getenv("GEMINI_MODEL", "google_genai:gemini-3.5-flash")
        self.agent = create_agent(
            model=self.model,
            system_prompt=(
                "You summarize documents clearly and faithfully. "
                "Preserve important facts, decisions, names, dates, and action items. "
                "Use concise bullets when helpful."
            ),
        )

    def summarize(self, text: str, context: str | None = None) -> str:
        prompt = self._build_prompt(text, context)
        result = self.agent.invoke({"messages": [{"role": "user", "content": prompt}]})
        return _extract_text(result)

    def _build_prompt(self, text: str, context: str | None) -> str:
        context_line = f"{context}\n\n" if context else ""
        return (
            f"{context_line}"
            "Summarize the following document text. Include:\n"
            "- Main idea\n"
            "- Key points\n"
            "- Any action items or important details\n\n"
            f"Document text:\n{text}"
        )


def _extract_text(result: dict) -> str:
    message = result["messages"][-1]

    if hasattr(message, "content") and message.content:
        return str(message.content)

    content_blocks = getattr(message, "content_blocks", None)
    if content_blocks:
        return "\n".join(
            block.get("text", "") for block in content_blocks if block.get("text")
        ).strip()

    return str(message)
