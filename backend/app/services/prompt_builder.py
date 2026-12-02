from app.schemas import ExplainRequest


DEFAULT_SYSTEM_PROMPT = """You explain selected text clearly and briefly.
Use the surrounding page context when it helps.
Return only valid JSON with this exact shape:
{
  "explanation": "Simple explanation",
  "example": "Example usage or illustration",
  "analogy": "Analogy if useful, otherwise empty string",
  "summary": "Short summary"
}
Do not wrap the JSON in Markdown.
"""


def build_explain_prompt(payload: ExplainRequest) -> str:
    return f"""{DEFAULT_SYSTEM_PROMPT}

Language: {payload.language}
Page title: {payload.page_title}
URL: {payload.url}

Context before:
{payload.context_before}

Selected text:
{payload.selected_text}

Context after:
{payload.context_after}
"""
