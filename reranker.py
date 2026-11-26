import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

tokenizer = AutoTokenizer.from_pretrained("BAAI/bge-reranker-base")
model = AutoModelForSequenceClassification.from_pretrained(
    "BAAI/bge-reranker-base"
)

def rerank(query, docs):

    pairs = [(query, doc.page_content) for doc in docs]

    inputs = tokenizer(
        pairs,
        padding=True,
        truncation=True,
        return_tensors="pt"
    )

    with torch.no_grad():
        scores = model(**inputs).logits.view(-1)

    ranked = sorted(
        zip(scores.tolist(), docs),
        key=lambda x: x[0],
        reverse=True
    )
    print('reranked:\n')
    print([doc.page_content for score, doc in ranked[:3]])

    return [doc for score, doc in ranked[:3]]