# RAGTAG Document Reader

EGR 444 final project - Nick Doran and Connor Valdez

This is a program that lets you ask questions about a folder of documents (PDFs or text files) and it gives you an answer from them. We made it with technicians in mind, like if you have a bunch of service manuals and you need to find one spec without digging through all of them.

## How it works

It's a RAG (retrieval augmented generation) program. Basically:

1. It reads all the PDF and txt files in the documents folder
2. It splits them into chunks of 60 words (with 10 words overlapping)
3. It turns each chunk into a TF-IDF vector
4. When you ask a question it turns that into a vector too and uses cosine similarity to find the closest chunks
5. It gives the best chunks plus your question to an LLM (google/flan-t5-base) and the LLM writes the answer

The LLM is told to only use the chunks it was given, and to say it doesn't know if the answer isn't there.

Everything runs on your own computer so you don't need an API key.

## Setup

You need Python 3.10 or newer and Git. If you're on Windows make sure you check "Add Python to PATH" when installing Python.

Clone the repo:

```
git clone https://github.com/nicholaswdoran/RAGTAG-Document-Reader.git
cd RAGTAG-Document-Reader
```

Make a virtual environment and turn it on.

Windows:
```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Mac/Linux:
```
python3 -m venv .venv
source .venv/bin/activate
```

You should see (.venv) at the start of the line in your terminal. If Windows gives you an error about running scripts being disabled, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` and try again.

Install the packages:

```
pip install -r requirements.txt
```

This takes a while because torch is pretty big.

## Running it

Run this from the main folder of the repo:

```
python Scripts/rag_search.py
```

The first time you run it, it has to download the flan-t5 model (about 1 GB) so be patient. After it loads you should see something like:

```
Indexed 11 documents into 51 chunks.
...
Ready.

Ask a question (or 'quit'):
```

Then just type a question. We put 10 sample service manuals in the documents folder (TCU-101 to TCU-110, they're made up machines) so you can test it. For example:

```
Ask a question (or 'quit'): What does fault code E90 mean on the TCU-101?
```

It will show you which document it thinks is most relevant, the passage it found, and then the answer. Type quit to stop.

If you want to use your own files, either put them in the documents folder or give it a folder when you run it:

```
python Scripts/rag_search.py path/to/your/folder
```

## Tips

- Put the machine name in your question. All the TCU manuals have the same parts (H2, F1, etc.) so if you just ask "what is the H2 resistance" it might grab the wrong one.
- TF-IDF matches words, not meaning, so try to use the same words the manual uses.
- Scanned PDFs won't work since there's no actual text in them.

## Settings

All the settings are in `configs/config.yaml`. You can change the chunk size, the overlap, how many chunks get sent to the LLM (top_k), the minimum similarity score, and which model it uses. If you change the overlap, keep it smaller than the chunk size or it will throw an error.

## Problems we ran into

- "No .txt or .pdf files found" usually means you're not running it from the main repo folder.
- If it seems stuck on "Loading language model" it's probably still downloading the model.
- If `python` isn't recognized on Windows try `py` instead.
- If you keep the repo in OneDrive, git can get locked up. Just move it somewhere else.

## Files

- `Scripts/rag_search.py` - the main program
- `configs/config.yaml` - settings
- `documents/` - the sample manuals
- `requirements.txt` - packages
- `notebooks/` and `Docs/` - our experiments and notes

Built with pypdf, scikit-learn, transformers, torch, and flan-t5.