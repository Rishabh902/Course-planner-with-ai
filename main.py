from dotenv import load_dotenv
load_dotenv()
from app.ingestion import load_documents
from app.chunking import chunk_text
from app.embeddings import get_embeddings
from app.vector_store import create_vector_store
from app.planner import generate_answer

def setup():
    docs = load_documents()
    chunks = []

    for doc in docs:
        for chunk in chunk_text(doc["text"]):
            chunks.append({
                "text": chunk,
                "source": doc["source"]
            })

    embeddings = get_embeddings()
    return create_vector_store(chunks, embeddings)
def main():
    print("Course Planning Assistant")
    vector_store = setup()
    while True:
        query = input("\nAsk your question (type 'exit'): ")

        if query.lower() == "exit":
            break
        answer, sources = generate_answer(vector_store, query)
        print("\nAnswer:")
        print(answer)

        print("\nSources:")
        print(sources)


if __name__ == "__main__":
    main()