"""Chunk PDFs, index them in ChromaDB (local TF-IDF vectors), retrieve and answer."""
import os
from pathlib import Path
import chromadb
from chromadb.config import Settings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer

class Index:
    def __init__(self, folder="data/pdfs"):
        split = RecursiveCharacterTextSplitter(chunk_size=120, chunk_overlap=20, separators=["\n", " "])
        self.chunks, meta = [], []
        for p in sorted(Path(folder).glob("*.pdf")):
            text = "\n".join(pg.extract_text() for pg in PdfReader(p).pages)
            for c in split.split_text(text):
                self.chunks.append(c); meta.append({"source": p.name})
        self.vec = TfidfVectorizer(ngram_range=(1, 2))
        vectors = self.vec.fit_transform(self.chunks).toarray().tolist()
        client = chromadb.EphemeralClient(Settings(anonymized_telemetry=False))
        self.col = client.get_or_create_collection("reports", metadata={"hnsw:space": "cosine"})
        self.col.upsert(ids=[str(i) for i in range(len(self.chunks))], documents=self.chunks,
                        embeddings=vectors, metadatas=meta)

    def search(self, q, k=3):
        r = self.col.query(query_embeddings=self.vec.transform([q]).toarray().tolist(), n_results=k)
        return [{"text": t, "source": m["source"]} for t, m in zip(r["documents"][0], r["metadatas"][0])]

def answer(index, q):
    hits = index.search(q)
    if os.getenv("USE_LLM") != "1":
        return {"answer": hits[0]["text"], "sources": hits}
    from openai import OpenAI
    r = OpenAI().chat.completions.create(model="gpt-4o", temperature=0, messages=[{"role": "user",
        "content": f"Answer only from this context: {hits}\nQuestion: {q}"}])
    return {"answer": r.choices[0].message.content, "sources": hits}
