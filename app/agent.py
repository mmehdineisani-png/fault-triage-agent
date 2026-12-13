"""Tool-use loop: the model searches the manual before it answers."""
import json
import os

from app.search import search

MODEL = os.getenv("MODEL", "claude-haiku-5-5")
MAX_STEPS = 4

SYSTEM = (
    "You help technicians triage fault reports. Always call search_manual first. "
    "Answer only from the search results, name the section you used, and state the severity. "
    "If nothing matches, say so and recommend escalating to a human. "
    "Never tell anyone to bypass a safety procedure."
)

TOOLS = [{
    "name": "search_manual",
    "description": "Search the maintenance manual for sections relevant to a fault.",
    "input_schema": {
        "type": "object",
        "properties": {"query": {"type": "string", "description": "English keywords"}},
        "required": ["query"],
    },
}]


def run_agent(report: str, client) -> dict:
    messages = [{"role": "user", "content": report}]
    sources: list[str] = []

    for _ in range(MAX_STEPS):
        response = client.messages.create(
            model=MODEL, max_tokens=1000, system=SYSTEM, tools=TOOLS, messages=messages
        )
        if response.stop_reason != "tool_use":
            answer = "".join(b.text for b in response.content if b.type == "text")
            return {"answer": answer, "sources": sources}

        messages.append({"role": "assistant", "content": response.content})
        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            hits = search(block.input.get("query", ""))
            sources += [h["title"] for h in hits if h["title"] not in sources]
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(hits),
            })
        messages.append({"role": "user", "content": results})

    return {"answer": "No answer within the step limit. Please escalate.", "sources": sources}
