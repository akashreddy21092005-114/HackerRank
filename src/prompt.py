def build_prompt(context: list[dict], text: str) -> str:
    context_text = "\n".join(str(item) for item in context)
    return f"Context:\n{context_text}\n\nMessage:\n{text}"
