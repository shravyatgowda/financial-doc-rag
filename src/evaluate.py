"""Recall@3: is the chunk with the right company and value retrieved? Retrieval only."""
import json, re, time
from pathlib import Path
from .rag import Index
def main():
    golden = json.loads(Path("data/golden.json").read_text())
    idx = Index()
    rows, times = [], []
    for g in golden:
        t = time.perf_counter(); hits = idx.search(g["q"]); times.append(time.perf_counter() - t)
        found = any(h["source"] == g["source"] and re.search(rf"\b{g['answer']}\b", h["text"]) for h in hits)
        rows.append({**g, "hit": bool(found)})
    m = {"questions": len(rows), "hits": sum(r["hit"] for r in rows),
         "recall_at_3": round(sum(r["hit"] for r in rows) / len(rows), 4),
         "max_retrieval_seconds": round(max(times), 4)}
    Path("output").mkdir(exist_ok=True)
    Path("output/results.json").write_text(json.dumps(rows, indent=2))
    Path("output/metrics.json").write_text(json.dumps(m, indent=2))
    print(m)
if __name__ == "__main__":
    main()
