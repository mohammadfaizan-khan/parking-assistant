from langchain_community.document_loaders import TextLoader

def load_documents():
    loader = TextLoader("data/parking_info.txt")
    documents = loader.load()
    return documents