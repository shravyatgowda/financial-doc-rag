from src.rag import Index
def test_search_returns_company():
    hits = Index().search("Cedar total revenue")
    assert any(h["source"] == "cedar.pdf" for h in hits)
