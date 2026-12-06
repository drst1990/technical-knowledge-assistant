# Technical Knowledge Assistant

A local Retrieval-Augmented Generation (RAG) application for searching and retrieving information from technical documents and job descriptions.

## Overview

The Technical Knowledge Assistant is a Python-based application that allows users to upload documents, process their content and search for relevant information using semantic similarity.

The project demonstrates the implementation of a modular RAG pipeline, combining document processing, text chunking, embedding generation and semantic retrieval in an interactive Streamlit interface.

The current version focuses on the retrieval component. Response generation is implemented through a configurable LLM interface and currently uses a simulated language model (`FakeLLM`).

## Features

- **Document upload:** Upload and process documents through a Streamlit interface.
- **Document processing:** Extract and prepare document content for further processing.
- **Text chunking:** Split document content into smaller text segments with configurable chunk size and overlap.
- **Embedding generation:** Convert text chunks into numerical vector representations.
- **Semantic search:** Retrieve relevant text chunks based on the semantic similarity between a user query and stored document chunks.
- **Source references:** Display retrieved text passages, document names and similarity scores.
- **Modular architecture:** Separate components for document management, embeddings, retrieval and response generation.
- **Automated testing:** Unit and integration tests covering the main application components.

## Architecture

The application follows a modular Retrieval-Augmented Generation architecture.

```text
User
 |
 v
Streamlit Interface
 |
 v
Document Management
 |
 v
Text Chunking
 |
 v
Embedding Generation
 |
 v
Knowledge Base
 |
 v
Semantic Retrieval
 |
 v
Context Builder
 |
 v
LLM Interface
 |
 v
Response + Retrieved Sources
```

### Retrieval workflow

1. The user uploads one or more documents.
2. Document content is processed and divided into smaller chunks.
3. An embedding model converts the chunks into vector representations.
4. The resulting chunks and embeddings are stored in the knowledge base.
5. The user's query is converted into an embedding.
6. Semantic search compares the query embedding with the stored chunk embeddings.
7. The most relevant chunks are selected and assembled into a context.
8. The context is passed to the configured language model interface.
9. Retrieved sources are displayed to the user.

## Technology Stack

- **Python** – Core application logic
- **Streamlit** – Interactive web interface
- **NumPy** – Numerical operations and vector similarity calculations
- **Pytest** – Unit and integration testing
- **Embedding model** – Semantic vector representations
- **LLM abstraction** – Configurable response generation using a common interface

## Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
cd technical-knowldedge-assistant
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Usage

Start the Streamlit application:

```powershell
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

Upload documents through the interface, process them and enter a question in the chat input.

The application retrieves relevant passages and displays the corresponding source information.

## Testing

Run the complete test suite:

```powershell
python -m pytest -v
```

The current development version passed all **50 automated tests**.

The tests cover document handling, chunking, embedding generation, semantic search, context building, the LLM interface and RAG integration.

## Current Limitations

The current version is a functional retrieval-focused prototype.

- Response generation currently uses `FakeLLM`, which returns a simulated response.
- Retrieved passages and their similarity scores are available, but a real language model does not yet generate context-based answers.
- The knowledge base is maintained in memory during the application session.
- Persistent document storage and advanced document management are not yet implemented.

No paid LLM API calls are required for the current demonstration.

## Future Improvements

Potential extensions include:

- Integration of a real LLM for context-grounded answer generation.
- Persistent storage of documents and embeddings.
- Improved document management and filtering.
- Support for additional document formats.
- More advanced retrieval strategies and relevance evaluation.

## Project Status

**Status: Functional MVP – Retrieval Pipeline Implemented**

The application demonstrates the core technical components of a local RAG system, including document processing, embedding generation, semantic retrieval and source transparency.