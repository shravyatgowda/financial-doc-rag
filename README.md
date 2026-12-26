# Financial Document RAG

PDF extraction, LangChain chunking, TF-IDF vectors in ChromaDB, optional GPT-4o answers.

## Run
```bash
pip install -r requirements.txt
python -m src.generate_data
python -m src.evaluate
uvicorn src.api:app
# GPT-4o answers: export OPENAI_API_KEY=... USE_LLM=1
pytest
```

## Layout
`src/` code · `data/` synthetic data · `output/` results of the last run · `tests/` tests

## Results
Recall@3: 70/80 (87.5%). Local retrieval takes a few milliseconds.

## Limitations
Synthetic documents. The score measures retrieval only, not generated answers or LLM latency.

MIT License.
