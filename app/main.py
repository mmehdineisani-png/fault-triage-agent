import anthropic
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.agent import run_agent

app = FastAPI(title="Fault Triage Agent")


class Report(BaseModel):
    text: str = Field(min_length=5, max_length=2000)


class Triage(BaseModel):
    answer: str
    sources: list[str]


def get_client():
    try:
        return anthropic.Anthropic()
    except anthropic.AnthropicError as exc:
        raise HTTPException(500, "LLM client is not configured") from exc


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/triage", response_model=Triage)
def triage(report: Report, client=Depends(get_client)):
    try:
        return run_agent(report.text, client)
    except (anthropic.AnthropicError, TypeError) as exc:
        raise HTTPException(502, "LLM request failed, check the API key") from exc
