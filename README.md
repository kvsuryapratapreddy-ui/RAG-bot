# Context-Aware PDF Question Answering System

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their contents through a conversational interface.

The system combines dense vector retrieval, keyword-based retrieval, neural reranking, and local LLM-based answer generation to retrieve relevant document passages and generate context-based responses.

## Features

- **PDF Ingestion:** Upload PDF documents and extract their text.
- **Document Chunking:** Split extracted text into smaller overlapping chunks.
- **Dense Retrieval:** Use FAISS and sentence embeddings to retrieve semantically relevant passages.
- **Keyword Retrieval:** Use BM25 to retrieve passages based on keyword relevance.
- **Hybrid Retrieval:** Combine dense and keyword-based search results.
- **Neural Reranking:** Use BAAI/bge-reranker-base to reorder retrieved passages according to query relevance.
- **Query Rewriting:** Use conversation history to transform follow-up questions into standalone search queries.
- **Conversational Interface:** Interact with the uploaded document through a Flask web application.
- **Chat History:** Store previous questions and generated answers using SQLite.
- **Local LLM Inference:** Generate responses using Llama 3.2 through Ollama.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| PDF Processing | PyPDFLoader |
| Text Chunking | RecursiveCharacterTextSplitter |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Keyword Retrieval | BM25 (rank_bm25) |
| Reranking | BAAI/bge-reranker-base |
| Deep Learning Framework | PyTorch |
| LLM | Llama 3.2 |
| LLM Runtime | Ollama |
| Database | SQLite |
| NLP Framework | Hugging Face Transformers |

## System Architecture

### 1. Document Ingestion

When a user uploads a PDF:

1. Flask receives the uploaded document.
2. PyPDFLoader extracts its contents.
3. RecursiveCharacterTextSplitter divides the document into chunks.
4. Each chunk is stored for retrieval.
5. BM25 indexes the tokenized document chunks.
6. Hugging Face embeddings convert document chunks into vector representations.
7. FAISS builds and saves the vector database.

**Current chunking configuration:**
- Chunk size: 500 characters
- Chunk overlap: 40 characters

**Embedding model:** `all-MiniLM-L6-v2`

### 2. Hybrid Retrieval

The system uses two retrieval approaches.

**Dense Retrieval — FAISS**

- Converts the query into an embedding.
- Performs semantic similarity search.
- Retrieves the top 5 relevant chunks.

**Keyword Retrieval — BM25**

- Tokenizes the user query.
- Calculates BM25 relevance scores.
- Retrieves the top 5 chunks based on keyword relevance.

The results from both retrieval methods are combined before reranking.

### 3. Neural Reranking

The retrieved passages are passed to:

`BAAI/bge-reranker-base`

The cross-encoder evaluates query-document relevance and assigns relevance scores.

The documents are sorted by their scores, and the top 3 passages are selected.

### 4. Query Rewriting

The system uses conversation history to rewrite follow-up questions into standalone search queries.

For example, a follow-up question containing references such as "it", "them", or "that" can be rewritten using previous conversation context.

This helps the retrieval system understand questions that depend on earlier messages.

The rewriting process uses Llama 3.2 through Ollama.

### 5. Answer Generation

The selected document chunks are combined into a context string.

The context and rewritten question are passed to Llama 3.2 through Ollama.

The model generates an answer using the retrieved context.

### 6. Conversational History

SQLite stores user questions and generated answers.

The stored conversation history is retrieved and supplied to the query rewriting component to help resolve references in follow-up questions.

## Project Structure

```text
AI_CHATBOT/
│
├── app.py
├── chatbot.py
├── chunks.py
├── ingest.py
├── retriever.py
├── reranker.py
├── query_rewritter.py
├── faiss_test.py
│
├── templates/
│   ├── index.html
│   └── input.html
│
├── data/
│
├── faiss_data/       # Generated FAISS index
├── uploads/          # Upload directory (if used)
│
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later (the exact tested version should be specified).
- Ollama installed.
- Git.

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_CHATBOT
```

### 2. Create a virtual environment

```bash
python -m venv rag_env
```

Activate it on Windows:

```powershell
.\rag_env\Scripts\Activate.ps1
```

### 3. Install dependencies

Install the libraries used by the application:

```bash
pip install flask langchain langchain-community langchain-text-splitters langchain-ollama langchain-huggingface sentence-transformers faiss-cpu rank-bm25 transformers torch pypdf
```

Note: This is a dependency installation list inferred from the source imports, not a tested or version-pinned requirements file.

### 4. Set up Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2
```

Ensure Ollama is running before starting the application.

### 5. Run the application

```bash
python app.py
```

Open the local Flask application in your browser:

```text
http://127.0.0.1:5000
```

## Current Limitations

- The application currently uses a single global conversation history rather than separate user sessions.
- Uploaded documents are saved using a fixed filename (`uploaded.pdf`).
- The retrieval indexes are stored locally and generated during ingestion.
- The current implementation does not include authentication or user-specific document isolation.
- Flask debug mode is enabled in the application and should be disabled before deployment.
- FAISS loading uses `allow_dangerous_deserialization=True`; only trusted local index files should be loaded.
- Answer quality and retrieval performance have not yet been evaluated using a formal benchmark.

## Future Improvements

- Implement user-specific chat sessions and document management.
- Add support for multiple PDF documents.
- Improve retrieval evaluation using metrics such as Recall@K, MRR, and nDCG.
- Add source attribution and page-level citations to generated answers.
- Implement streaming responses.
- Add document management and deletion functionality.
- Optimize retrieval and reranking latency.
- Add automated tests and structured logging.
- Deploy the application with production-ready configuration.

## Project Objective

The objective of this project is to explore and implement a document-based Retrieval-Augmented Generation pipeline that combines semantic search, keyword retrieval, neural reranking, query rewriting, and local language model inference.

The project focuses on understanding how individual retrieval and generation components work together to build a context-aware question-answering system.
