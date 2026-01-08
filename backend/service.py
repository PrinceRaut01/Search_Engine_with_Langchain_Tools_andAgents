from backend.llm import llm

def ai_search(query: str) -> str:
    prompt = f"""
    You are an AI search engine.
    Answer the user's question clearly and accurately.

    Question: {query}
    """
    response = llm.invoke(prompt)
    return response.content
