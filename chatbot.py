from langchain_ollama import OllamaLLM
from retriever import hybrid_search



llm = OllamaLLM(model='llama3.2')

def get_answer(question):

    chunks = hybrid_search(question)

    context = "\n\n".join(chunk.page_content for chunk in chunks)
  

    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}
    """

    answer = llm.invoke(prompt)

    return answer
