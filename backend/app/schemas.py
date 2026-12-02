from pydantic import BaseModel, Field


class ExplainRequest(BaseModel):
    selected_text: str = Field(min_length=1)
    context_before: str = ""
    context_after: str = ""
    page_title: str = ""
    url: str = ""
    language: str = "auto"
    prompt_id: str = "default"


class ExplainResponse(BaseModel):
    explanation: str
    example: str
    analogy: str = ""
    summary: str
