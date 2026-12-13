"""Small keyword search (TF-IDF style) over the manual sections."""
import math
import re
from pathlib import Path

MANUAL = Path(__file__).resolve().parent.parent / "data" / "manual.md"
STOPWORDS = {"the", "a", "is", "and", "or", "of", "to", "but", "not", "does", "if"}


def tokenize(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOPWORDS]


def load_sections(path: Path = MANUAL) -> list[dict]:
    sections = []
    for block in path.read_text(encoding="utf-8").split("## ")[1:]:
        title, _, body = block.partition("\n")
        sections.append({"title": title.strip(), "text": body.strip()})
    return sections


def search(query: str, top_k: int = 2) -> list[dict]:
    sections = load_sections()
    docs = [tokenize(s["title"] + " " + s["text"]) for s in sections]
    scored = []
    for section, words in zip(sections, docs):
        score = 0.0
        for term in set(tokenize(query)):
            df = sum(term in d for d in docs)
            if df:
                score += words.count(term) * math.log(1 + len(docs) / df)
        if score > 0:
            scored.append((score, section))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [section for _, section in scored[:top_k]]
