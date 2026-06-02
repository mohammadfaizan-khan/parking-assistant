from app.rag.retriever import get_retriever

def test_retriever():
    retriever = get_retriever()

    docs = retriever.get_relevant_documents("parking charges")

    assert len(docs) > 0