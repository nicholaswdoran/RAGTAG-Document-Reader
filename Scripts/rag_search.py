
# RAG Document Search
# LOAD    - read .txt and .pdf files from a folder
# CHUNK   - split each document into overlapping pieces of words
# INDEX   - convert every chunk into a TF-IDF vector
# RETRIEVE- embed the user's query the same way, rank chunks by cosine similarity
# SELECT  - the document whose chunk scores highest is the "most accurate" document
# AUGMENT - build a prompt (context + question) you could send to any LLM

# Install:  pip install scikit-learn pypdf
# Run:      python rag_search.py ./my_documents


import sys
from pathlib import Path

from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load
def read_file(path: Path) -> str:
    """Return the raw text of a .txt or .pdf file."""
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return path.read_text(encoding="utf-8", errors="ignore")


def load_documents(folder: str) -> dict:
    """Return {filename: text} for every .txt / .pdf in the folder."""
    docs = {}
    for path in sorted(Path(folder).iterdir()):
        if path.suffix.lower() in {".txt", ".pdf"}:
            text = read_file(path).strip()
            if text:
                docs[path.name] = text
    return docs


# Chunk
def chunk_text(text: str, size: int = 150, overlap: int = 30) -> list:
    """Split text into chunks of `size` words; neighbors share `overlap` words."""
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, max(len(words), 1), step)]


# index , retreive, select
class RAGSearch:
    def __init__(self, folder: str):
        self.docs = load_documents(folder)
        if not self.docs:
            raise ValueError(f"No .txt or .pdf files found in {folder}")

        # Chunk database
        self.chunks, self.sources = [], []
        for name, text in self.docs.items():
            for chunk in chunk_text(text):
                self.chunks.append(chunk)
                self.sources.append(name)

        # TF-IDF
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.chunk_vectors = self.vectorizer.fit_transform(self.chunks)

    def search(self, query: str, top_k: int = 3) -> list:
        """Return the top_k best chunks as (filename, score, chunk_text)."""
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.chunk_vectors).ravel()
        best = scores.argsort()[::-1][:top_k]
        return [(self.sources[i], float(scores[i]), self.chunks[i]) for i in best]

    def best_document(self, query: str) -> tuple:
        """Pick the single most relevant document (by its best-scoring chunk)."""
        filename, score, chunk = self.search(query, top_k=1)[0]
        return filename, score, chunk


# augment
def build_prompt(query: str, results: list) -> str:
    """The 'A' in RAG: stuff retrieved text into the prompt for an LLM."""
    context = "\n\n".join(f"[{name}]\n{chunk}" for name, _, chunk in results)
    return (
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say you don't know.\n\n"
        f"Context:\n{context}\n\nQuestion: {query}\nAnswer:"
    )


#command line
if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "./documents"
    rag = RAGSearch(folder)
    print(f"Indexed {len(rag.docs)} documents into {len(rag.chunks)} chunks.\n")

    while True:
        query = input("Ask a question (or 'quit'): ").strip()
        if query.lower() in {"quit", "exit", ""}:
            break

        filename, score, chunk = rag.best_document(query)
        if score == 0:
            print("No relevant document found.\n")
            continue

        print(f"\nMost relevant document: {filename}  (similarity = {score:.3f})")
        print(f"Best passage: {chunk[:300]}...\n")

        # temp
        print("--- Prompt for LLM ---")
        print(build_prompt(query, rag.search(query, top_k=2)))
        print("----------------------\n")