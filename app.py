
import streamlit as st
from io import BytesIO

from pypdf import PdfReader

from assistant.document import Document
from assistant.rag import RAG
from assistant.knowledgebase import KnowledgeBase
from assistant.embedding import EmbeddingModel


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Technical Knowledge Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("Technical Knowledge Assistant")
st.caption("A local Retrieval-Augmented Generation (RAG) application")


# --------------------------------------------------
# Cached resources
# --------------------------------------------------

@st.cache_resource
def load_embedding_model():
    return EmbeddingModel()


# --------------------------------------------------
# Session state
# --------------------------------------------------

if "knowledge_base" not in st.session_state:
    st.session_state.knowledge_base = KnowledgeBase()

if "embedding_model" not in st.session_state:
    with st.spinner("Loading embedding model..."):
        st.session_state.embedding_model = load_embedding_model()

if "rag" not in st.session_state:
    st.session_state.rag = RAG(
        knowledge_base=st.session_state.knowledge_base,
        embedding_model=st.session_state.embedding_model,
    )

if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# Document extraction
# --------------------------------------------------

def extract_text(uploaded_file) -> str:
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".txt"):
        return uploaded_file.getvalue().decode("utf-8-sig")

    if file_name.endswith(".pdf"):
        pdf = PdfReader(BytesIO(uploaded_file.getvalue()))

        pages = []
        for page in pdf.pages:
            pages.append(page.extract_text() or "")

        return "\n\n".join(pages)

    raise ValueError("Unsupported file format.")


# --------------------------------------------------
# Sidebar: Document upload
# --------------------------------------------------

with st.sidebar:
    st.header("Knowledge Base")

    uploaded_files = st.file_uploader(
        "Upload documents",
        type=["txt", "pdf"],
        accept_multiple_files=True,
    )

    if st.button("Process documents", use_container_width=True):
        if not uploaded_files:
            st.warning("Please upload at least one document.")
        else:
            for uploaded_file in uploaded_files:

                if uploaded_file.name in st.session_state.processed_files:
                    st.info(f"{uploaded_file.name} was already processed.")
                    continue

                try:
                    with st.spinner(f"Processing {uploaded_file.name}..."):

                        content = extract_text(uploaded_file)

                        if not content.strip():
                            st.warning(
                                f"{uploaded_file.name} contains no extractable text."
                            )
                            continue

                        document = Document(
                            title=uploaded_file.name,
                            content=content,
                            source=uploaded_file.name,
                        )

                        st.session_state.knowledge_base.add_document_with_chunks(
                            document,
                            max_chars=1200,
                            overlap=150,
                        )

                        chunks = st.session_state.knowledge_base.get_chunks()

                        # Embed only the chunks belonging to this document.
                        for chunk in chunks:
                            if (
                                chunk.source == uploaded_file.name
                                and chunk.embedding is None
                            ):
                                st.session_state.embedding_model.embed_chunk(chunk)

                        st.session_state.processed_files.add(uploaded_file.name)

                    st.success(f"{uploaded_file.name} processed successfully.")

                except Exception as error:
                    st.error(f"Error processing {uploaded_file.name}: {error}")

    st.divider()

    st.subheader("Indexed documents")

    documents = st.session_state.knowledge_base.get_documents()

    if documents:
        for document in documents:
            st.write(f"📄 {document.title}")
    else:
        st.caption("No documents indexed yet.")

    st.metric("Documents", len(documents))
    st.metric(
        "Text chunks",
        len(st.session_state.knowledge_base.get_chunks()),
    )


# --------------------------------------------------
# Chat history
# --------------------------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("Retrieved sources"):
                for source in message["sources"]:
                    st.markdown(
                        f"**{source['title']}**  \n"
                        f"File: {source['file']}  \n"
                        f"Similarity: {source['score']:.3f}"
                    )
                    st.write(source["content"])
                    st.divider()


# --------------------------------------------------
# Chat input
# --------------------------------------------------

query = st.chat_input("Ask a question about your documents...")

if query:

    st.session_state.messages.append(
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):

        if not st.session_state.knowledge_base.get_chunks():
            answer = (
                "The knowledge base is empty. "
                "Please upload and process documents first."
            )
            sources = []

        else:
            try:
                with st.spinner("Searching knowledge base..."):

                    answer, results = st.session_state.rag.answer_with_sources(
                        query=query,
                        top_k=3,
                    )

                    sources = [
                        {
                            "title": chunk.document_title,
                            "file": chunk.source,
                            "score": score,
                            "content": chunk.content,
                        }
                        for chunk, score in results
                    ]

            except Exception as error:
                answer = f"An error occurred: {error}"
                sources = []

        st.markdown(answer)

        if sources:
            with st.expander("Retrieved sources"):
                for source in sources:
                    st.markdown(
                        f"**{source['title']}**  \n"
                        f"File: {source['file']}  \n"
                        f"Similarity: {source['score']:.3f}"
                    )
                    st.write(source["content"])
                    st.divider()

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "sources": sources,
        }
    )
