from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# 1. Load PDF

loader = PyPDFLoader("test.pdf")

documents = loader.load()


# 2. Split text

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)



# 3. Embedding model

embedding_model = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)



# 4. Create FAISS database

db = FAISS.from_documents(
    chunks,
    embedding_model
)


print("Database created")


# 5. Search

query = "WHO WAS THE AUTHOR?"


results = db.similarity_search(
    query,
    k=3
)


for result in results:
    print("----------------")
    print(result.page_content[:300]) 