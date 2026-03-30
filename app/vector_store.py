from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

def create_vector_store(docs, embeddings):
    documents = []

    for doc in docs:
        text = doc["text"]
        source = doc["source"]

        documents.append(
            Document(page_content=text, metadata={"source": source})
        )

    return FAISS.from_documents(documents, embeddings)