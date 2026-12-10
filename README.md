
# RAGTAG Document Reader

EGR 444 final project by Nick Doran and Connor Valdez (URI).

**Live app:** https://ragtag-document-reader-impv9zgtwxyvaxjyt7jfvp.streamlit.app/

## About

RAGTAG lets a technician ask questions about service manuals instead of searching through them by hand. It finds the passages that best match the question, then a language model (FLAN-T5) writes an answer using only those passages. The passages are shown too, so you can check the answer.

There are two search options in the sidebar:

- **TF-IDF:** matches on keywords. Good for part numbers and fault codes.
- **Fine-Tuned Semantic Transformer:** a MiniLM model we fine-tuned on electronics questions. Matches on meaning, so the question doesn't need the same wording as the manual.

The app comes with 10 sample manuals for fictional machines (TCU-101 to TCU-110). Example questions:

- What is the resistance of heater 3 in TCU-101?
- What is the control circuit fuse rating on the TCU-104?
- What does fault code E90 mean on the TCU-104?

## Running it locally

You need Python 3.10 to 3.12 and Git.

```bash
git clone https://github.com/nicholaswdoran/RAGTAG-Document-Reader.git
cd RAGTAG-Document-Reader
python -m venv .venv
```

Activate the virtual environment:

- Windows: `.venv\Scripts\activate`
- Mac/Linux: `source .venv/bin/activate`

Then install the packages and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501. The first run takes a few minutes because it downloads the language model.

## Using your own documents

Put `.pdf` or `.txt` files in the `documents` folder and restart the app. Scanned PDFs won't work because there's no text to read.

## Training and evaluation

The fine-tuned model is already in `models/electronics`, so this is optional.

```bash
python src/train.py      # fine-tunes MiniLM on the ElectricalElectronicsIR dataset
python src/evaluate.py   # compares TF-IDF, BM25, pretrained, fine-tuned, and hybrid retrieval
```

All settings are in `configs/config.yaml`.

## Files

```
app.py                Streamlit app
src/rag_search.py     TF-IDF search and answer generation
src/rag_semantic.py   search with the fine-tuned model
src/train.py          model training
src/evaluate.py       model evaluation
configs/config.yaml   settings
models/electronics/   fine-tuned model
documents/            manuals the app searches
```

## Credits

Built with Streamlit, sentence-transformers, and Hugging Face Transformers. Uses [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), [flan-t5-base](https://huggingface.co/google/flan-t5-base), and the [ElectricalElectronicsIR](https://huggingface.co/datasets/disham993/ElectricalElectronicsIR) dataset.