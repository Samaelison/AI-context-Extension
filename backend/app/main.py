from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.schemas import ExplainRequest, ExplainResponse
from app.services.llm_client import LlmError, build_fallback_response, explain_with_llm
from app.services.prompt_builder import build_explain_prompt

app = FastAPI(title="AI Context Sidebar Backend", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    settings = get_settings()

    return {
        "status": "ok",
        "llm_provider": settings.llm_provider,
        "llm_model": settings.llm_model,
    }


@app.post("/explain", response_model=ExplainResponse)
async def explain(payload: ExplainRequest) -> ExplainResponse:
    settings = get_settings()
    prompt = build_explain_prompt(payload)

    try:
        return await explain_with_llm(payload, prompt, settings)
    except LlmError as exc:
        if settings.llm_mock_fallback:
            return build_fallback_response(payload, prompt, exc)

        raise HTTPException(status_code=502, detail=str(exc)) from exc
