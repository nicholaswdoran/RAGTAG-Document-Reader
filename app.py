
import streamlit as st
from pathlib import Path

# Import existing RAG systems
from src import rag_search
from src import rag_semantic

# Project directory
ROOT = Path(__file__).resolve().parent
DOCUMENTS = ROOT / "documents"

# Page configuration
st.set_page_config(
    page_title="RAGTAG Document Reader",
    page_icon="📚",
    layout="wide"
)

# Application header
st.title("RAGTAG - Technical Document Reader")

st.markdown(
    "An intelligent technical documentation assistant "
    "for electrical engineers and technicians."
)

# Sidebar
st.sidebar.header("Model Configuration")

retrieval_method = st.sidebar.radio(
    "Select Retrieval Model",
    [
        "TF-IDF",
        "Fine-Tuned Semantic Transformer"
    ]
)
top_k = st.sidebar.slider(
    "Number of Retrieved Passages",
    min_value=1,
    max_value=5,
    value=2
)
min_similarity = st.sidebar.slider(
    "Minimum Similarity",
    min_value=0.0,
    max_value=1.0,
    value=0.35 if retrieval_method != "TF-IDF" else 0.0,
    step=0.05,
    key=retrieval_method
)

# Load and cache retrieval models
@st.cache_resource
def load_rag(method):

    if method == "TF-IDF":
        return rag_search.RAGSearch(str(DOCUMENTS))
    return rag_semantic.RAGSearch(str(DOCUMENTS))

# Load and cache the language model
@st.cache_resource
def load_llm():
    return rag_search.load_generator()

# Initialize models
try:
    with st.spinner("Loading document retrieval model..."):
        rag = load_rag(retrieval_method)
    with st.spinner("Loading language model..."):
        generator = load_llm()

except Exception as error:
    st.error(f"Model initialization failed: {error}")
    st.stop()

# Display system information
col1, col2, col3 = st.columns(3)
col1.metric(
    "Documents",
    len(rag.docs)
)
col2.metric(
    "Indexed Passages",
    len(rag.chunks)
)
col3.metric(
    "Retrieval Model",
    "TF-IDF" if retrieval_method == "TF-IDF" else "MiniLM"
)

# Display available documents
with st.sidebar.expander("Available Documents"):
    for name in rag.docs:
        st.write(name)

# Question input
with st.form("question_form"):
    query = st.text_area(
        "Ask a technical question",
        placeholder="What is the resistance of heater 3 in TCU-101?",
        height=100
    )
    submitted = st.form_submit_button(
        "Search Documentation",
        use_container_width=True
    )

# Retrieve and generate answer
if submitted:
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching technical documentation..."):

            results = rag.search(
                query,
                top_k=top_k
            )
        # Reject irrelevant results
        results = [
            result for result in results
            if result[1] > min_similarity
        ]
        if not results:

            st.warning(
                "No sufficiently relevant documentation found."
            )
        else:
            filename, score, chunk = results[0]
            # Build augmented prompt
            prompt = rag_search.build_prompt(
                query,
                results
            )
            # Generate response
            with st.spinner("Generating answer..."):
                answer = rag_search.generate_answer(
                    generator,
                    prompt
                )
            # Display answer
            st.subheader("Generated Answer")
            st.write(answer)
            # Display best document
            st.subheader("Most Relevant Document")
            st.write(filename)
            st.metric(
                "Cosine Similarity",
                f"{score:.4f}"
            )

            # Download source document
            file_path = DOCUMENTS / filename
            if file_path.is_file():
                st.download_button(
                    label="Download Source Document",
                    data=file_path.read_bytes(),
                    file_name=filename,
                    mime=(
                        "application/pdf"
                        if file_path.suffix.lower() == ".pdf"
                        else "text/plain"
                    )
                )

            # Display ranked passages
            st.subheader("Retrieved Evidence")
            for rank, (name, similarity, passage) in enumerate(
                results, start=1
            ):
                with st.expander(
                    f"Rank {rank}: {name} "
                    f"| Similarity: {similarity:.4f}"
                ):
                    st.write(passage)
            # Show augmented prompt
            with st.expander("View LLM Prompt"):

                st.code(prompt, language="text")


# Footer
st.divider()
st.caption(
    "RAGTAG | Electrical Engineering Machine Learning Project"
)
st.caption(
    "AI-generated responses should be verified "
    "against the original technical documentation."
)
