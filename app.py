
import streamlit as st

from document_processor import extract_text, split_text

from rag_pipeline import (
    create_embeddings,
    retrieve_relevant_chunks,
    generate_answer
)

st.set_page_config(
    page_title="Personal AI Knowledge Assistant",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Personal AI Knowledge Assistant")
st.write("Upload documents and ask questions using AI.")

with st.sidebar:
    st.header("📁 Document Manager")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if st.button("Process Document"):

        if uploaded_file is not None:

            try:
                with st.spinner("Processing document..."):

                    uploaded_file.seek(0)

                    pages = extract_text(uploaded_file)
                    chunks = split_text(pages)

                    if not chunks:
                        st.error("No readable text found.")
                    else:
                        embeddings = create_embeddings(chunks)

                        st.session_state.pages = pages
                        st.session_state.chunks = chunks
                        st.session_state.embeddings = embeddings

                        st.success("Document processed!")

            except Exception as e:
                st.error(f"Processing error: {e}")

if "chunks" in st.session_state:

    st.divider()

    col1, col2 = st.columns(2)

    col1.metric("Total Pages", len(st.session_state.pages))
    col2.metric("Total Chunks", len(st.session_state.chunks))

    st.divider()

    st.subheader("💬 Chat With Your Documents")

    question = st.text_input(
        "Ask a question",
        placeholder="What is Artificial Intelligence?"
    )

    if st.button("Ask AI"):

        if question.strip():

            try:
                with st.spinner("Searching and generating answer..."):

                    results = retrieve_relevant_chunks(
                        question,
                        st.session_state.chunks,
                        st.session_state.embeddings,
                        top_k=3
                    )

                    api_key = st.secrets.get(
                        "GEMINI_API_KEY", ""
                    )

                    if not api_key:
                        st.error("Gemini API key is missing.")
                    else:
                        answer = generate_answer(
                            question,
                            results,
                            api_key
                        )

                        st.subheader("🤖 AI Answer")
                        st.write(answer)

                    st.subheader("📚 Retrieved Sources")

                    for i, result in enumerate(results):

                        with st.expander(
                            f"Source {i+1} - Page {result['page']}"
                        ):
                            st.write(result["text"])
                            st.caption(
                                f"Similarity: {result['score']:.4f}"
                            )

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.warning("Enter a question.")

else:
    st.info("Upload a PDF and click Process Document.")

st.divider()

st.caption("Powered by Python, Streamlit, RAG and Gemini AI")
