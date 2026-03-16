# AI Knowledge Assistant

A lightweight end-to-end **Retrieval-Augmented Generation (RAG)** demo built with **Python**, **Streamlit**, **LangChain**, **Chroma**, and **OpenAI-compatible models**.

This project demonstrates a complete RAG workflow with two connected stages:

- **Offline knowledge ingestion**: upload a TXT file, split the text into chunks, generate embeddings, and store them in a vector database
- **Online question answering**: retrieve relevant context from the vector store and generate grounded answers through a conversational interface

This repository focuses on practical RAG engineering instead of only calling an LLM API.

---

## Project Overview

Large language models are powerful, but they cannot reliably answer questions about private or newly uploaded documents unless those documents are connected to the model during inference.

This project solves that problem with a simple and complete RAG pipeline:

1. A user uploads a text document
2. The system preprocesses and chunks the content
3. Each chunk is embedded and stored in a local vector database
4. During question answering, the system retrieves the most relevant chunks
5. The LLM generates an answer grounded in the retrieved context

This design helps reduce hallucination and makes the chatbot more useful for domain-specific knowledge bases.

---

## Demo Screenshots

### Offline Knowledge Base Upload
This page is used to upload a TXT document and index its content into the vector database.

![Knowledge Base Upload Service](./screenshots/upload_interface.png)

### Online Question Answering Interface
This page allows users to ask natural language questions and receive answers grounded in the indexed knowledge base.

![AI Knowledge Assistant](./screenshots/qa_interface.png)

---

## Key Features

- TXT file upload for knowledge base creation
- Automatic text splitting for long documents
- Embedding-based indexing with persistent Chroma storage
- MD5-based duplicate content detection
- Conversational RAG question answering interface
- Streaming response generation
- Session-based chat history support
- Separate offline and online interfaces built with Streamlit

---

## System Workflow

### 1. Offline Pipeline: Knowledge Ingestion
The offline pipeline is responsible for building the knowledge base.

Main steps:

- Upload a TXT file through the Streamlit interface
- Read and decode the file content
- Generate an MD5 hash to avoid duplicate indexing
- Split long text into chunks
- Generate embeddings for each chunk
- Store chunk content and metadata in Chroma

This stage prepares the document for semantic retrieval.

### 2. Online Pipeline: Retrieval-Augmented QA
The online pipeline handles user queries.

Main steps:

- Accept a natural language question from the user
- Convert the vector store into a retriever
- Retrieve the most relevant chunks
- Pass the retrieved context and the user question into the RAG chain
- Stream the final answer back to the interface
- Save conversation history for multi-turn interaction

This stage enables grounded conversational question answering over the uploaded knowledge base.

---

## Tech Stack

- **Python**
- **Streamlit**
- **LangChain**
- **Chroma**
- **OpenAI-compatible API**
- **RecursiveCharacterTextSplitter**
- **RunnableWithMessageHistory**

---

## Project Structure

```bash
.
├── app_file_uploader.py        # Streamlit app for offline file upload and indexing
├── knowledge_base.py           # Text splitting, embedding, deduplication, vector storage
├── vector_stores.py            # Vector store initialization and retriever creation
├── rag.py                      # Core RAG pipeline logic
├── app_qa.py                   # Streamlit app for online question answering
├── file_history_store.py       # Local chat history persistence
├── config_data.py              # Project configuration
├── requirements.txt
├── README.md
└── screenshots/
    ├── upload_interface.png
    └── qa_interface.png
```

---

## Core Modules

### `knowledge_base.py`
Implements the offline ingestion logic.

Responsibilities:
- read uploaded text content
- split long content into chunks
- generate metadata
- check duplicate content with MD5
- insert chunked text into the Chroma vector store

### `vector_stores.py`
Initializes the persistent Chroma database and exposes a retriever interface for downstream RAG usage.

### `rag.py`
This is the core module of the online pipeline.

It connects:
- the retriever
- the prompt template
- the LLM
- the conversation workflow

This module is responsible for producing final answers based on retrieved knowledge.

### `file_history_store.py`
Manages local conversation history, making multi-turn question answering possible.

### `app_file_uploader.py`
Provides the Streamlit frontend for knowledge base ingestion.

### `app_qa.py`
Provides the Streamlit frontend for user-facing question answering.

---

## Why This Project Matters

This project shows not only that I can call an LLM API, but also that I understand the core engineering workflow behind a practical RAG application:

- document ingestion
- chunking strategy
- vector indexing
- semantic retrieval
- prompt grounding
- chat history handling
- UI integration

It is designed as a small but complete AI application rather than a single isolated script.

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/itnann/rag-chatbot.git
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

config_data.py contains the API key. Add your API configuration:

```config_data.py
api_key=your_api_key_here
```

If your project uses additional model settings, configure them in `.env` or `config_data.py`.

### 5. Run the offline upload app

```bash
streamlit run app_file_uploader.py
```

### 6. Run the online QA app

```bash
streamlit run app_qa.py
```

---

## Example Use Case

A simple example workflow:

1. Upload a TXT file containing product information, internal documentation, or policy content
2. Let the system build the vector index
3. Ask questions such as:
   - "Summarize the key information in this document."
   - "What does the document say about size recommendations?"
   - "What are the main differences between the listed options?"
4. Receive an answer grounded in the uploaded document instead of a generic model response

---

## Current Limitations

This project currently has several limitations:

- only TXT files are supported
- retrieval quality depends on chunking strategy
- no reranking module is included yet
- no formal evaluation pipeline has been added yet
- local history storage is simple and not production-grade
- the UI is designed for demo usage rather than large-scale deployment

---

## Future Improvements

Planned improvements include:

- support for PDF and DOCX files
- metadata-aware retrieval
- reranking for better retrieval precision
- answer citation display
- evaluation framework for retrieval and answer quality
- deployment with FastAPI plus frontend integration
- support for pgvector or Supabase-based vector storage

---

## What I Learned

Through this project, I gained hands-on experience with:

- building an end-to-end RAG workflow
- integrating vector databases into LLM applications
- designing a basic ingestion and retrieval pipeline
- handling multi-turn conversation history
- creating user-facing Streamlit interfaces for AI applications

This project helped me move from simple LLM API calls to building a more complete AI system.

---

## Resume Description

Built an end-to-end RAG application with Streamlit, LangChain, Chroma, and OpenAI-compatible models. Implemented an offline ingestion pipeline for document chunking, embedding, and vector storage, as well as an online QA pipeline for retrieval-based conversational answering with chat history support.

---

## License

This project is for learning, experimentation, and portfolio demonstration.
