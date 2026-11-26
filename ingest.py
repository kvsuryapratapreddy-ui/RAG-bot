from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import pickle
from rank_bm25 import BM25Okapi

def ingest(pdf_path):
   loader = PyPDFLoader(pdf_path)
   docs = loader.load()

   splitter = RecursiveCharacterTextSplitter(chunk_size = 500,chunk_overlap = 40)

   chunks = splitter.split_documents(docs)
   with open('chunks.pkl','wb') as f:
         pickle.dump(chunks,f)
   tokenized_docs = [ doc.page_content.lower().split() for doc in chunks]
   bm25 = BM25Okapi(tokenized_docs)
   with open('bm25.pkl','wb') as f:
      pickle.dump(bm25,f)

   model = HuggingFaceEmbeddings( model_name = 'all-MiniLM-L6-v2')

   db = FAISS.from_documents(chunks,model)

   db.save_local('faiss_data')
