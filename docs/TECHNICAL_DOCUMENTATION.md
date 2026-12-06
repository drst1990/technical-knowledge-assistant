# Technical Documentation
## Technical Knowledge Assistant

**Project:** Technical Knowledge Assistant  
**Type:** Local Retrieval-Augmented Generation (RAG) Application  
**Language:** Python  
**Interface:** Streamlit  
**Status:** Functional MVP

---

## 1. System Overview

The Technical Knowledge Assistant is a modular application designed to retrieve relevant information from technical documents and job descriptions.

The system implements the retrieval component of a Retrieval-Augmented Generation architecture. It processes documents, divides their content into smaller text segments, generates vector embeddings and retrieves relevant passages based on semantic similarity.

The application separates document processing, knowledge management, semantic retrieval, context construction and language model interaction into individual components.

This separation improves maintainability and allows individual components to be tested and extended independently.

## 2. System Architecture

The main processing pipeline consists of the following stages:

1. Document ingestion
2. Document processing
3. Text chunking
4. Embedding generation
5. Knowledge base management
6. Semantic retrieval
7. Context construction
8. Language model interaction
9. Source presentation

### 2.1 Application Flow

```text
                  USER
                    |
                    v
             STREAMLIT UI
                    |
          +---------+---------+
          |                   |
          v                   v
    Document Upload       User Query
          |                   |
          v                   v
   Document Manager     Embedding Model
          |                   |
          v                   v
    Text Chunking       Query Embedding
          |
          v
   Embedding Generation
          |
          v
     KNOWLEDGE BASE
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
   Response and Sources
```

## 3. Core Components

### 3.1 Document

**Module:** `assistant/document.py`

The Document component represents an individual source document.

It contains the relevant document metadata and textual content.

Main responsibilities:

- Store document title.
- Store document content.
- Store source information.
- Provide access to document content.
- Support content-based searches through the document interface.

### 3.2 Document Chunking

**Module:** `assistant/chunk.py`  
**Module:** `assistant/chunk_document.py`

Documents are divided into smaller text segments called chunks.

Chunking reduces the amount of text processed during retrieval and allows the system to identify relevant passages instead of returning entire documents.

The current implementation uses configurable character-based chunking.

Default configuration:

| Parameter | Value | Description |
|---|---:|---|
| Chunk size | 1,200 characters | Maximum target size of a chunk |
| Overlap | 150 characters | Shared text between consecutive chunks |

The overlap preserves contextual continuity between adjacent chunks.

Chunks retain their source information and document title so that retrieved passages can be attributed to their original documents.

### 3.3 Embedding Model

**Module:** `assistant/embedding.py`

The embedding component converts text into numerical vector representations.

Each document chunk receives an embedding that represents its semantic content.

During a search, the user's query is converted into an embedding using the same embedding model.

This allows the system to compare the semantic representations of queries and document chunks.

### 3.4 Knowledge Base

**Module:** `assistant/knowledgebase.py`

The KnowledgeBase manages the documents and their associated chunks.

It provides the central interface for storing and retrieving information.

Main methods:

| Method | Responsibility |
|---|---|
| `add_document()` | Adds a document |
| `add_chunks()` | Adds multiple chunks |
| `add_document_with_chunks()` | Processes a document and stores its chunks |
| `get_documents()` | Returns stored documents |
| `get_chunks()` | Returns stored chunks |
| `search_documents()` | Searches documents by text content |
| `search_chunks()` | Searches chunks by text content |
| `search_semantic()` | Performs semantic retrieval |

The knowledge base currently stores its data in memory.

### 3.5 Semantic Search

**Module:** `assistant/knowledgebase.py`

Semantic search identifies document chunks that are relevant to a given query.

The process consists of the following steps:

1. Validate the query and search parameters.
2. Generate an embedding for the query.
3. Compare the query embedding with the stored chunk embeddings.
4. Apply the configured minimum similarity threshold.
5. Sort the results by similarity score.
6. Return the highest-ranked chunks up to the configured `top_k` value.

The current implementation uses a NumPy dot product to calculate similarity:

```python
score = float(np.dot(query_embedding, chunk.embedding))
```

The ranking therefore depends on the numerical properties and normalization of the embeddings produced by the embedding model.

The search method supports:

- `top_k`: Maximum number of returned chunks.
- `min_score`: Minimum accepted similarity score.

### 3.6 Context Builder

**Module:** `assistant/build_context.py`

The Context Builder combines retrieved chunks into a context string.

This context is used as input for the language model interface.

The purpose is to provide the response generation component with relevant source information instead of requiring it to process the entire document collection.

### 3.7 Language Model Interface

**Modules:** `assistant/llm.py`, `assistant/fake_llm.py`, `assistant/llm_factory.py`

The application uses an abstraction for language model interaction.

This separates the RAG pipeline from the implementation of a specific language model provider.

The current development configuration uses `FakeLLM`.

The simulated model returns a predefined response and allows the retrieval pipeline and interface to be tested without requiring paid API calls.

A separate LLM client implementation is available for potential integration with an external language model provider.

**Current limitation:** The application does not yet generate genuine AI answers from retrieved context. The retrieval and context construction stages are implemented, while the current response generation is simulated.

### 3.8 RAG Pipeline

**Modules:** `assistant/rag.py`, `assistant/rag_pipeline.py`

The RAG component coordinates the main retrieval and response generation workflow.

Its responsibilities include:

- Validate user queries.
- Retrieve relevant chunks from the knowledge base.
- Construct the context.
- Build the prompt.
- Pass the prompt to the configured language model.
- Return the response and, where requested, the retrieved sources.

The RAG component does not directly implement document processing or embedding generation. These responsibilities remain delegated to their respective components.

## 4. User Interface

**Module:** `app.py`

The user interface is implemented with Streamlit.

The interface provides the following functionality:

- Upload documents.
- Process uploaded documents.
- Display the number of indexed documents and text chunks.
- Enter natural-language queries.
- Display the generated or simulated response.
- Display retrieved source passages.
- Show similarity scores and source information.

The interface allows users to inspect which document passages were retrieved for a particular query.

## 5. Testing Strategy

The project uses Pytest for automated testing.

The test suite includes unit tests and integration tests.

### 5.1 Unit Tests

Unit tests cover individual components, including:

- Document handling
- Chunk creation
- Chunking behaviour
- Embedding generation
- Knowledge base operations
- Similarity calculations
- Context construction
- LLM interface and factory

### 5.2 Integration Tests

Integration tests verify the interaction between multiple components.

The RAG integration tests cover the retrieval pipeline and its behaviour with populated and empty knowledge bases.

Semantic search tests verify the ranking of chunks based on their similarity scores.

### 5.3 Test Results

The current development version completed the automated test suite successfully.

**Result: 50 passed, 0 failed.**

The tests provide coverage of the implemented core functionality. They do not constitute a performance benchmark or a complete evaluation of answer quality from a real language model.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web-based user interface |
| NumPy | Vector operations |
| Pytest | Automated testing |
| Embedding model | Semantic text representation |
| FakeLLM | Simulated response generation |

## 7. Data Management and Limitations

The current implementation is designed as a local prototype.

The knowledge base stores documents and chunks in memory. Consequently, the indexed data is not guaranteed to persist after the application process ends.

The current implementation does not include:

- Persistent vector database storage
- User authentication
- Multi-user access management
- Production deployment infrastructure
- Automated evaluation of generated answers
- Genuine LLM-based answer generation in the default configuration

The application should therefore be considered a functional prototype rather than a production-ready knowledge management system.

## 8. Potential Future Extensions

The modular architecture provides several opportunities for further development:

1. Integrate a real language model for context-grounded answer generation.
2. Introduce persistent storage for documents and embeddings.
3. Extend document ingestion to additional file formats.
4. Implement document deletion and metadata-based filtering.
5. Evaluate retrieval quality using dedicated test datasets.
6. Improve ranking through alternative similarity measures or hybrid search.
7. Add answer citations linking generated statements to retrieved passages.

## 9. Conclusion

The Technical Knowledge Assistant demonstrates the implementation of a modular retrieval pipeline for document-based question answering.

The project combines document processing, text chunking, embedding generation, semantic retrieval and context construction in an interactive application.

The successful execution of 50 automated tests demonstrates that the implemented core components work together as expected in the tested scenarios.

The architecture is designed to support further development, particularly the integration of a genuine language model and persistent knowledge storage.