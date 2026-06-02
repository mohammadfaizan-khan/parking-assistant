from langchain_community.vectorstores import FAISS
from app.rag.embeddings import get_embeddings

def get_retriever():
    embeddings = get_embeddings()

    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    return retriever