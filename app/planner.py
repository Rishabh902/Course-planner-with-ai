from app.retriever import get_relevant_docs
from app.llm import get_llm, build_prompt

def generate_answer(vector_store, query):
    docs = get_relevant_docs(vector_store, query)

    # Combine all retrieved text
    context = ""
    sources = []

    for doc in docs:
        context += doc.page_content + "\n\n"
        sources.append(doc.metadata.get("source", "unknown"))

    llm = get_llm()
    prompt = build_prompt(context, query)

    result = llm.invoke(prompt)

    return result.content, sources