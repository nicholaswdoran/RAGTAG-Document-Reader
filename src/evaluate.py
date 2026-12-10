
# Evaluate document retrieval models
from pathlib import Path
import yaml
import numpy as np
import re
import time
from datasets import load_dataset
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load configuration
ROOT = Path(__file__).resolve().parent.parent
with open(ROOT / "configs" / "config.yaml", "r") as file:
    config = yaml.safe_load(file)

# Load testing dataset
dataset = load_dataset(config["dataset"]["name"])
test_data = dataset["test"]
test_data = test_data.select(
    range(
        min(
            len(test_data),
            config["evaluation"]["test_samples"]
        )
    )
)
questions = list(test_data["question"])

# Remove identical passages from the search corpus
passages = list(dict.fromkeys(test_data["passage_text"]))
passage_ids = {
    text: i for i, text in enumerate(passages)
}
correct_ids = [
    passage_ids[text]
    for text in test_data["passage_text"]
]


print(f"Testing questions: {len(questions)}")
print(f"Candidate passages: {len(passages)}")

# Evaluate a similarity score matrix
def evaluate_scores(scores, model_name):

    top_k = config["evaluation"]["top_k"]
    recall_1 = 0
    recall_5 = 0
    recall_10 = 0
    reciprocal_ranks = []
    for i, row in enumerate(scores):
        ranked = np.argsort(-row, kind="stable")
        correct = correct_ids[i]
        recall_1 += int(correct in ranked[:1])
        recall_5 += int(correct in ranked[:5])
        recall_10 += int(correct in ranked[:10])
        rank = int(
            np.where(ranked == correct)[0][0]
        ) + 1
        reciprocal_ranks.append(
            1 / rank if rank <= top_k else 0
        )

    n = len(questions)
    print(f"\nModel: {model_name}")
    print(f"Recall@1:  {recall_1 / n:.4f}")
    print(f"Recall@5:  {recall_5 / n:.4f}")
    print(f"Recall@10: {recall_10 / n:.4f}")
    print(f"MRR@{top_k}:    {np.mean(reciprocal_ranks):.4f}")


# Model 1: TF-IDF
print("\nEvaluating TF-IDF...")

vectorizer = TfidfVectorizer(
    stop_words=config["tfidf"]["stop_words"],
    ngram_range=tuple(config["tfidf"]["ngram_range"]),
    max_features=config["tfidf"]["max_features"],
    min_df=config["tfidf"]["min_df"],
    max_df=config["tfidf"]["max_df"]
)

passage_vectors = vectorizer.fit_transform(passages)

question_vectors = vectorizer.transform(questions)

tfidf_scores = cosine_similarity(
    question_vectors,
    passage_vectors
)

evaluate_scores(tfidf_scores, "TF-IDF")

# Model 2: BM25
print("\nEvaluating BM25...")

def tokenize(text):
    return re.findall(r"\w+", text.lower())
bm25 = BM25Okapi(
    [tokenize(text) for text in passages]
)
bm25_scores = np.array([
    bm25.get_scores(tokenize(question))
    for question in questions
])
evaluate_scores(bm25_scores, "BM25")

# Evaluate sentence transformer
def evaluate_transformer(model_path, model_name):
    print(f"\nLoading {model_name}...")
    model = SentenceTransformer(str(model_path))
    model.max_seq_length = config["embedding"]["max_seq_length"]
    passage_embeddings = model.encode(
        passages,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    start = time.perf_counter()
    question_embeddings = model.encode(
        questions,
        normalize_embeddings=True,
        show_progress_bar=True
    )
    scores = cosine_similarity(
        question_embeddings,
        passage_embeddings
    )
    elapsed = time.perf_counter() - start
    evaluate_scores(scores, model_name)
    print(
        f"Average query time: "
        f"{elapsed / len(questions):.4f} seconds "
        f"(batched)"
    )
    return scores


# Model 3: Pretrained transformer
evaluate_transformer(
    config["embedding"]["base_model"],
    "Pretrained Transformer"
)
# Model 4: Fine-tuned transformer
tuned_scores = evaluate_transformer(
    ROOT / config["embedding"]["model_path"],
    "Fine-Tuned Transformer"
)


# Model 5: Hybrid retrieval
# Reciprocal Rank Fusion

def reciprocal_rank_scores(scores):
    order = np.argsort(
        -scores,
        axis=1,
        kind="stable"
    )
    ranks = np.empty_like(order)
    np.put_along_axis(
        ranks,
        order,
        np.broadcast_to(
            np.arange(1, scores.shape[1] + 1),
            scores.shape
        ),
        axis=1
    )

    return 1.0 / (60 + ranks)

hybrid_scores = (
    0.5 * reciprocal_rank_scores(bm25_scores)
    + 0.5 * reciprocal_rank_scores(tuned_scores)
)
evaluate_scores(
    hybrid_scores,
    "Hybrid BM25 + Fine-Tuned Transformer"
)
