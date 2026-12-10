
# RAG Document Search
# LOAD     - read .txt and .pdf files from a folder
# CHUNK    - split each document into overlapping pieces of words
# INDEX    - convert every chunk into a TF-IDF vector
# RETRIEVE - embed the user's query and rank chunks by cosine similarity
# SELECT   - select the document whose chunk scores highest
# AUGMENT  - build a prompt containing context and the question
# GENERATE - use an LLM to generate an answer from the context

# Install: pip install -r requirements.txt
# Run:     python rag_search.py documents

import sys
import yaml
from pathlib import Path

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from transformers import pipeline


# Load Hyperparameters
with open(Path(__file__).resolve().parent.parent / "configs" / "config.yaml", "r") as file:
    config = yaml.safe_load(file)

# Load
def read_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    return path.read_text(encoding="utf-8", errors="ignore")


def load_documents(folder: str) -> dict:
    docs = {}

    for path in sorted(Path(folder).iterdir()):
        if path.suffix.lower() in {".txt", ".pdf"}:
            text = read_file(path).strip()

            if text:
                docs[path.name] = text

    return docs


# Chunk
def chunk_text(
    text: str,
    size: int = config["chunking"]["size"],
    overlap: int = config["chunking"]["overlap"]
) -> list:

    # Ensure chunking parameters are valid
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError(
            "Chunk size must be positive and overlap must be "
            "nonnegative and smaller than chunk size."
        )

    words = text.split()
    step = size - overlap

    return [
        " ".join(words[i:i + size])
        for i in range(0, max(len(words), 1), step)
    ]



# Index, Retrieve, Select
class RAGSearch:
    def __init__(self, folder: str):
        self.docs = load_documents(folder)
        if not self.docs:
            raise ValueError(
                f"No .txt or .pdf files found in {folder}"
            )

        # Chunk database
        self.chunks, self.sources = [], []
        for name, text in self.docs.items():
            for chunk in chunk_text(text):
                self.chunks.append(chunk)
                self.sources.append(name)

        # Load trained transformer
        model_path = (
            Path(__file__).resolve().parent.parent
            / config["embedding"]["model_path"]
        )
        print("Loading trained embedding model...")
        self.encoder = SentenceTransformer(
            str(model_path)
        )
        # Convert chunks into dense embeddings
        self.chunk_vectors = self.encoder.encode(
            [
                f"{name}\n{chunk}"
                for name, chunk in zip(
                    self.sources, self.chunks
                )
            ],
            convert_to_numpy=True,

            normalize_embeddings=True,

            show_progress_bar=True
        )
    # Retrieve relevant chunks
    def search(
        self,
        query: str,
        top_k: int = config["retrieval"]["top_k"]
    ) -> list:

        # Convert question into an embedding
        query_vec = self.encoder.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        # Calculate cosine similarity
        scores = cosine_similarity(
            query_vec,
            self.chunk_vectors
        ).ravel()

        # Rank chunks by similarity
        best = scores.argsort()[::-1][:top_k]
        return [
            (
                self.sources[i],
                float(scores[i]),
                self.chunks[i]
            )
            for i in best
        ]

    # Select most relevant document
    def best_document(self, query: str) -> tuple:
        filename, score, chunk = self.search(
            query,
            top_k=1
        )[0]
        return filename, score, chunk


# Augment
def build_prompt(query: str, results: list) -> str:
    context = "\n\n".join(
        f"[{name}]\n{chunk}"
        for name, _, chunk in results
    )
    return (
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, "
        "say you don't know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\nAnswer:"
    )


# LLM
def load_generator():
    return pipeline(
        "text2text-generation",
        model=config["llm"]["model"]
    )


def generate_answer(generator, prompt: str) -> str:
    result = generator(
        prompt,
        max_new_tokens=config["llm"]["max_new_tokens"],
        truncation=config["llm"]["truncation"]
    )
    return result[0]["generated_text"]


# Command Line
if __name__ == "__main__":
    # Use command line folder or default YAML folder
    folder = (
        sys.argv[1]
        if len(sys.argv) > 1
        else config["documents"]["folder"]
    )
    # Load and index documents
    print("Loading documents, please wait...")
    rag = RAGSearch(folder)
    print(
        f"Indexed {len(rag.docs)} documents "
        f"into {len(rag.chunks)} chunks.\n"
    )

    # Load language model
    print("Loading language model, please wait...")
    print(f"Model: {config['llm']['model']}")
    generator = load_generator()
    print("Ready.\n")

    # User question loop
    while True:
        query = input(
            "Ask a question (or 'quit'): "
        ).strip()
        if query.lower() in {"quit", "exit", ""}:
            break
        # Find the most relevant document
        filename, score, chunk = rag.best_document(query)
        # Check minimum similarity threshold
        if score <= config["semantic_retrieval"]["min_similarity"]:
            print("No relevant document found.\n")
            continue
        # Display the selected document
        print(
            f"\nMost relevant document: {filename} "
            f"(similarity = {score:.3f})"
        )
        print(f"Best passage: {chunk[:300]}...\n")


        # Retrieve and rank all passages
        results = rag.search(
            query,
            top_k=len(rag.chunks)
        )

        # Only accept passages from the selected document
        results = [
            result for result in results
            if result[0] == filename
            and result[1] > config["semantic_retrieval"]["min_similarity"]
        ]

        # Select the highest-ranking passages
        results = results[:config["retrieval"]["top_k"]]

        # Check that relevant passages exist
        if not results:
            print("No relevant passages found.\n")
            continue

        # Build the LLM prompt
        prompt = build_prompt(query, results)

        # Generate and display the answer
        print("Answer:", generate_answer(generator, prompt))
        print("----------------------\n")