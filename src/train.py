
# Train 
from pathlib import Path
import yaml
import torch
from datasets import load_dataset
from sentence_transformers import (
    SentenceTransformer,
    SentenceTransformerTrainer,
    SentenceTransformerTrainingArguments,
    losses
)
from sentence_transformers.training_args import BatchSamplers


# Load hyperparameters
ROOT = Path(__file__).resolve().parent.parent
with open(ROOT / "configs" / "config.yaml", "r") as file:
    config = yaml.safe_load(file)
train_config = config["training"]

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# Load dataset
print("Loading electronics dataset...")
dataset = load_dataset(config["dataset"]["name"])


# Prepare training and validation data
train_data = dataset["train"]
val_data = dataset["validation"]


# Shuffle and select samples
train_data = train_data.shuffle(
    seed=train_config["seed"]
)
train_data = train_data.select(
    range(
        min(
            len(train_data),
            train_config["train_samples"]
        )
    )
)

val_data = val_data.select(
    range(
        min(
            len(val_data),
            train_config["validation_samples"]
        )
    )
)
# Keep only the question and relevant passage
train_data = train_data.select_columns(
    ["question", "passage_text"]
)

val_data = val_data.select_columns(
    ["question", "passage_text"]
)

print(f"Training samples: {len(train_data)}")
print(f"Validation samples: {len(val_data)}")


# Load pretrained transformer
model = SentenceTransformer(
    config["embedding"]["base_model"],
    device=device
)
model.max_seq_length = config["embedding"]["max_seq_length"]


# Define loss function
loss = losses.MultipleNegativesRankingLoss(model)


# Configure training
args = SentenceTransformerTrainingArguments(
    output_dir=str(ROOT / "results" / "training"),
    num_train_epochs=train_config["epochs"],
    per_device_train_batch_size=train_config["batch_size"],
    per_device_eval_batch_size=train_config["batch_size"],
    learning_rate=train_config["learning_rate"],
    warmup_ratio=train_config["warmup_ratio"],
    weight_decay=train_config["weight_decay"],
    batch_sampler=BatchSamplers.NO_DUPLICATES,
    eval_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="eval_loss",
    greater_is_better=False,
    save_total_limit=2,
    logging_steps=10,
    seed=train_config["seed"],
    fp16=False,
    report_to="none"
)


# Initialize trainer
trainer = SentenceTransformerTrainer(
    model=model,
    args=args,
    train_dataset=train_data,
    eval_dataset=val_data,
    loss=loss
)


# Train the model
print("Starting training...")
trainer.train()

# Save training history
trainer.save_state()


# Save trained neural network
model_path = ROOT / config["embedding"]["model_path"]
model.save_pretrained(str(model_path))
print(f"Model saved to: {model_path}")
