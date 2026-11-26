from langchain_ollama import OllamaLLM

llm = OllamaLLM(model='llama3.2')


def query_rewritter(history,question):
    prompt = f"""
You are a query rewriter for a document-based RAG system.

Rewrite the user's question into a concise standalone search query.

Rules:
- Preserve the user's exact intent.
- Preserve every technical term exactly.
- Never replace, remove, or invent technical terms.
- Do not turn the query into a request to find a PDF, website, or external resource.
- Do not answer the question.
- Do not add explanations.
- Use conversation history only to resolve references such as "it", "them", "that", or "second one".
- Return ONLY the rewritten search query.

Conversation history:
{history}

User question:
{question}

Rewritten query:
"""
    result = llm.invoke(prompt)
    print(result)

    return result.strip()