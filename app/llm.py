from langchain_openai import ChatOpenAI

def get_llm():
    return ChatOpenAI()

def build_prompt(context, question):
    prompt = f"""
You are a course planning assistant.

Answer only from the given context.
If you don't know, say "I don't know".

Context:
{context}

Question:
{question}

Answer:
"""
    return prompt