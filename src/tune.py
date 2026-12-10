import gc
import yaml
import torch
import optuna

from pathlib import Path
from datasets import load_dataset

from sentence_transformers import (
    SentenceTransformer,
    SentenceTransformerTrainer,
    SentenceTransformerTrainingArguments,
    losses
)

from sentence_transformers.training_args import BatchSamplers
from sentence_transformers.evaluation import InformationRetrievalEvaluator


# Project directory
ROOT = Path(__file__).resolve().parent.parent


# Load hyperparameters
with open(ROOT / "configs" / "config.yaml", "r") as file:
    config = yaml.safe_load(file)

optimization = config["optimization"]

device = "cuda" if torch.cuda.is_available() else "cpu"

print("Device:", device)


# Load dataset
dataset = load_dataset(config["dataset"]["name"])


# Clean dataset
def clean_dataset(data):

    data = data.filter(
        lambda row: bool(
            row["question"]
            and row["passage_text"]
            and row["question"].strip()
            and row["passage_text"].strip()
        )
    )

    data = data.map(
        lambda row: {
            "question": " ".join(row["question"].split()),
            "passage_text": " ".join(
                row["passage_text"].split()
            )
        }
    )

    return data


# Prepare training and validation data
train_data = clean_dataset(dataset["train"])
val_data = clean_dataset(dataset["validation"])


# Shuffle training data
train_data = train_data.shuffle(
    seed=config["training"]["seed"]
)


# Select training subset
train_data = train_data.select(
    range(
        min(
            len(train_data),
            optimization["train_samples"]
        )
    )
)


# Select validation subset
val_data = val_data.select(
    range(
        min(
            len(val_data),
            optimization["validation_samples"]
        )
    )
)


# Select required columns
train_data = train_data.select_columns(
    ["question", "passage_text"]
)

val_data = val_data.select_columns(
    ["question", "passage_text"]
)


# Build validation retrieval corpus
queries = {}
corpus = {}
relevant_docs = {}
passage_ids = {}

for i, row in enumerate(val_data):

    query_id = str(i)
    passage = row["passage_text"]

    if passage not in passage_ids:
        passage_id = str(len(passage_ids))
        passage_ids[passage] = passage_id
        corpus[passage_id] = passage

    passage_id = passage_ids[passage]

    queries[query_id] = row["question"]
    relevant_docs[query_id] = {passage_id}


# Validation retrieval evaluator
evaluator = InformationRetrievalEvaluator(
    queries=queries,
    corpus=corpus,
    relevant_docs=relevant_docs,
    mrr_at_k=[10],
    name="validation",
    show_progress_bar=False,
    write_csv=False
)


# Optuna objective function
def objective(trial):

    # Automatically select hyperparameters
    learning_rate = trial.suggest_float(
        "learning_rate",
        optimization["learning_rate_min"],
        optimization["learning_rate_max"],
        log=True
    )

    batch_size = trial.suggest_categorical(
        "batch_size",
        optimization["batch_sizes"]
    )

    epochs = trial.suggest_int(
        "epochs",
        optimization["epochs_min"],
        optimization["epochs_max"]
    )

    warmup_ratio = trial.suggest_float(
        "warmup_ratio",
        optimization["warmup_ratio_min"],
        optimization["warmup_ratio_max"]
    )

    weight_decay = trial.suggest_float(
        "weight_decay",
        optimization["weight_decay_min"],
        optimization["weight_decay_max"]
    )


    print(f"\nStarting Trial {trial.number}")
    print(trial.params)


    # Load fresh pretrained model for every trial
    model = SentenceTransformer(
        config["embedding"]["base_model"],
        device=device
    )

    model.max_seq_length = config[
        "embedding"
    ]["max_seq_length"]


    # Define loss function
    loss = losses.MultipleNegativesRankingLoss(model)


    # Training arguments
    args = SentenceTransformerTrainingArguments(

        output_dir=str(
            ROOT / "results" / "optuna"
            / f"trial_{trial.number}"
        ),

        num_train_epochs=epochs,

        per_device_train_batch_size=batch_size,

        per_device_eval_batch_size=32,

        learning_rate=learning_rate,

        warmup_ratio=warmup_ratio,

        weight_decay=weight_decay,

        batch_sampler=BatchSamplers.NO_DUPLICATES,

        eval_strategy="no",

        save_strategy="no",

        logging_steps=10,

        seed=config["training"]["seed"],

        fp16=False,

        report_to="none"
    )


    # Initialize trainer
    trainer = SentenceTransformerTrainer(
        model=model,
        args=args,
        train_dataset=train_data,
        loss=loss
    )


    # Train and evaluate
    try:

        trainer.train()

        metrics = evaluator(model)

        score = metrics["validation_cosine_mrr@10"]

        print(f"Trial {trial.number} MRR: {score:.6f}")

        return score

    finally:

        # Release GPU memory after each trial
        del trainer
        del loss
        del model

        gc.collect()

        if torch.cuda.is_available():
            torch.cuda.empty_cache()


# Create results directory
(ROOT / "results").mkdir(exist_ok=True)


# Create Optuna study
study = optuna.create_study(

    study_name="ragtag_optimization",

    direction="maximize",

    storage="sqlite:///results/optuna.db",

    load_if_exists=True,

    sampler=optuna.samplers.TPESampler(
        seed=config["training"]["seed"]
    )
)


# Run optimization
study.optimize(
    objective,
    n_trials=optimization["trials"]
)


# Display results
print("\nOptimization Complete")

print("Best Trial:", study.best_trial.number)

print("Best Validation MRR:", study.best_value)

print("\nBest Hyperparameters:")

for name, value in study.best_params.items():
    print(f"{name}: {value}")


# Save best hyperparameters
with open(
    ROOT / "results" / "best_hyperparameters.yaml",
    "w"
) as file:

    yaml.safe_dump(
        study.best_params,
        file
    )


# Save all experiment results
study.trials_dataframe().to_csv(
    ROOT / "results" / "optuna_results.csv",
    index=False
)

print("\nResults saved.")