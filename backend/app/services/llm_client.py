import json

import httpx

from app.config import Settings
from app.schemas import ExplainRequest, ExplainResponse


class LlmError(RuntimeError):
    pass


async def explain_with_llm(payload: ExplainRequest, prompt: str, settings: Settings) -> ExplainResponse:
    if settings.llm_provider == "mock":
        return build_mock_response(payload, prompt, provider_detail="mock provider")

    if settings.llm_provider == "openai_compatible":
        return await explain_with_openai_compatible(prompt, settings)

    raise LlmError(f"Unsupported LLM_PROVIDER: {settings.llm_provider}")


async def explain_with_openai_compatible(prompt: str, settings: Settings) -> ExplainResponse:
    url = f"{settings.llm_base_url}/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.llm_api_key}",
    }
    body = {
        "model": settings.llm_model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a concise multilingual reading assistant. "
                    "Return only valid JSON matching the requested schema."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.3,
        "max_tokens": 900,
    }

    try:
        async with httpx.AsyncClient(timeout=settings.llm_timeout_seconds) as client:
            response = await client.post(url, headers=headers, json=body)
            response.raise_for_status()
    except httpx.HTTPError as exc:
        raise LlmError(f"LLM request failed: {exc}") from exc

    try:
        data = response.json()
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise LlmError("LLM returned an unexpected response shape") from exc

    return parse_structured_response(content)


def parse_structured_response(content: str) -> ExplainResponse:
    cleaned = strip_markdown_json_fence(content.strip())

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise LlmError("LLM response was not valid JSON") from exc

    try:
        return ExplainResponse(
            explanation=str(data["explanation"]).strip(),
            example=str(data["example"]).strip(),
            analogy=str(data.get("analogy", "")).strip(),
            summary=str(data["summary"]).strip(),
        )
    except KeyError as exc:
        raise LlmError(f"LLM JSON is missing required field: {exc}") from exc


def strip_markdown_json_fence(content: str) -> str:
    if not content.startswith("```"):
        return content

    lines = content.splitlines()

    if len(lines) >= 3 and lines[0].startswith("```") and lines[-1].strip() == "```":
        return "\n".join(lines[1:-1]).strip()

    return content


def build_mock_response(payload: ExplainRequest, prompt: str, provider_detail: str) -> ExplainResponse:
    return ExplainResponse(
        explanation=(
            f"Mock backend response from {provider_detail}. "
            "Configure LM Studio to get a real local model explanation."
        ),
        example=f"Selected text: {payload.selected_text}",
        analogy="The backend is ready like an adapter socket; LM Studio is the device you will plug in.",
        summary=f"Prompt prepared with {len(prompt)} characters.",
    )


def build_fallback_response(payload: ExplainRequest, prompt: str, error: Exception) -> ExplainResponse:
    return build_mock_response(payload, prompt, provider_detail=f"fallback after error: {error}")
