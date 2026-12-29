from typing import Any

from agent2agent.core.exceptions import ResponseParsingError


def extract_text_part(part: Any) -> str:
    """Extract text from an A2A SDK Part wrapper or a plain part."""
    if hasattr(part, "root"):
        part = part.root
    text = getattr(part, "text", None)
    if isinstance(text, str):
        return text
    return ""


def extract_task_text(result: Any) -> str:
    """Pull text artifacts from an A2A task or streaming task update."""
    if isinstance(result, tuple) and len(result) == 2:
        result = result[0]

    artifacts = getattr(result, "artifacts", None)
    if artifacts:
        texts: list[str] = []
        for artifact in artifacts:
            for part in getattr(artifact, "parts", []) or []:
                text = extract_text_part(part)
                if text:
                    texts.append(text)
        if texts:
            return "".join(texts)

    if isinstance(result, str) and result.strip():
        return result
    raise ResponseParsingError("A2A response contained no text artifacts")
