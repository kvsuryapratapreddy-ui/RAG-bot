from langchain_community.vectorstores import FAISS
from rank_bm25 import BM25Okapi
import pickle
from langchain_community.embeddings import HuggingFaceEmbeddings
import numpy as np
from reranker import rerank

embedding_model = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


 
def similarity_search(question):
    db = FAISS.load_local(
    "faiss_data",
    embedding_model,
    allow_dangerous_deserialization=True
)


    answer = db.similarity_search(question,k = 5)
    print("similarity:",[x.page_content for x in answer])
    return answer

def keyword_search(question):
    with open('bm25.pkl','rb') as f:
       bm25 = pickle.load(f)

    with open('chunks.pkl','rb') as f:
       DOCS = pickle.load(f)  
    scores = bm25.get_scores(question.lower().split())
    top_scores_indices = np.argsort(scores)[::-1][:5]
    result = [DOCS[i] for i in top_scores_indices]
    print('BM25:',[x.page_content for x in result])
    return result

  
def hybrid_search(question):
   
    S_r = similarity_search(question)
    results = S_r
    K_r = keyword_search(question)
    for _ in K_r :
        if _ not in results:
            results.append(_)

    unique_docs = []
    seen = set()

    for doc in results:
        text = doc.page_content

        if text not in seen:
           seen.add(text)
           unique_docs.append(doc)

    return rerank(question,list(results))    



