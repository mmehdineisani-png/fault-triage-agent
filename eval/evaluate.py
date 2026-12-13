"""Retrieval evaluation: is the expected section ranked first?"""
from app.search import search

CASES = [
    ("track shows occupied although no train is there", "Axle counter"),
    ("signal is dark, lamp broken", "Signal lamp"),
    ("switch motor cannot reach end position because of ice", "Point machine"),
    ("train loses radio connection", "Radio link"),
    ("screen of the operator is frozen", "Operator display"),
    ("switch is stuck", "Point machine"),
]

hits = 0
for query, expected in CASES:
    result = search(query, top_k=1)
    ok = bool(result) and result[0]["title"].startswith(expected)
    hits += ok
    print(f"{'OK  ' if ok else 'FAIL'} {query}")
print(f"Accuracy: {hits}/{len(CASES)}")
