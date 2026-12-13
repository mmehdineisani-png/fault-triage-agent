# Fault Triage Agent

A small LLM agent that reads a fault report, searches a maintenance manual with a tool call,
and suggests the next step with its source.

**Demo project.** The manual in `data/` is invented and must not be used for real maintenance.
Built with help from an AI coding assistant.

## Stack
Python, FastAPI, Claude API (tool use), Docker, PowerShell, pytest

## Run
    pip install -r requirements-dev.txt
    export ANTHROPIC_API_KEY=...      # PowerShell: $env:ANTHROPIC_API_KEY="..."
    uvicorn app.main:app --reload     # open http://localhost:8000/docs

## Test and evaluate (no API key needed)
    python -m pytest
    python -m eval.evaluate

## Limitations
- Keyword search only, so synonyms can fail (see the evaluation). Embeddings would be the next step.
- The evaluation covers retrieval, not the quality of the model's answers.
