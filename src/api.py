from functools import lru_cache
from fastapi import FastAPI
from .rag import Index, answer
app = FastAPI(title="Financial Document RAG")
index = lru_cache(maxsize=1)(Index)
@app.get("/ask")
def ask(q: str):
    return answer(index(), q)
