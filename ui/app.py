import streamlit as st

from app.ingestion import load_documents
from app.chunking import chunk_text
from app.embeddings import get_embeddings
from app.vector_store import create_vector_store
from app.planner import generate_answer

st.title("🎓 Course Planning Assistant")

# Load data (run once)
@st.cache_resource
def setup():
    docs = load_documents()

    all_chunks = []
    for doc in docs:
        chunks = chunk_text(doc["text"])
        all_chunks.extend(chunks)

    embeddings = get_embeddings()
    vector_store = create_vector_store(all_chunks, embeddings)

    return vector_store

vector_store = setup()

# Input
query = st.text_input("Ask your question:")

if st.button("Submit"):
    if query:
        response, sources = generate_answer(vector_store, query)

        st.subheader(" Answer")
        st.write(response)

        st.subheader(" Sources")
        st.write(sources)
    else:
        st.warning("Please enter a question")