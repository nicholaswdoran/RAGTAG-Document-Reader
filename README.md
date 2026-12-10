# Technician Document Assistant (RAG)

**EGR 444: Advanced Machine Learning for Engineering Applications, University of Rhode Island**
**Team:** Nick Doran & Connor Valdez

A Retrieval-Augmented Generation (RAG) tool that reads technical documentation (datasheets, service manuals, build procedures) and lets technicians and engineers ask plain-English questions like:

> *"What is the maximum supply voltage for this op-amp?"*
> *"What's the torque spec for the terminal block screws?"*

The tool finds the most relevant passages in the documents, passes them to a Large Language Model (LLM), and returns an answer **with the source page cited** so the user can verify it.

**Two ways to use it:**
1. **With Claude (main use case):** Claude downloads this repository, the user uploads their documentation and asks a question, Claude runs the tool to search the documents, then answers using the passages it found. See [Using with Claude](#using-with-claude).
2. **Standalone web app:** Run the Streamlit app locally or use the online demo.

---

## Table of Contents

1. [Goals](#goals)
2. [How It Works](#how-it-works)
3. [Datasets](#datasets)
4. [Project Structure](#project-structure)
5. [Getting Started (Download & Run)](#getting-started-download--run)
6. [Using with Claude](#using-with-claude)
7. [Using the Web App](#using-the-web-app)
8. [Evaluation](#evaluation)
9. [Schedule](#schedule)
10. [Contributing (Team Workflow)](#contributing-team-workflow)
11. [Risks & Fallback Plan](#risks--fallback-plan)
12. [Acknowledgments](#acknowledgments)

---

## Goals

### Main goal
Build a question-answering assistant that searches electrical/electronics documentation and gives accurate, source-backed answers to technicians and engineers.

### Specific objectives
- **Document ingestion:** Extract clean text from PDF datasheets and manuals.
- **Retrieval comparison:** Compare three ways of finding relevant passages:
  - **BM25**: classic keyword matching
  - **Dense embeddings**: meaning-based search with a sentence-embedding model
  - **Hybrid**: a weighted combination of both
- **Optimization (stretch):** Fine-tune the embedding model on domain data and add a neural reranker.
- **Grounded answers:** The LLM answers only from retrieved text and always shows its sources.
- **Measure accuracy:** Score retrieval and answers on a held-out test set.
- **Deploy:** Host a public web demo on Streamlit Community Cloud.
- **Claude-ready tool:** Package the repo so Claude can download it, search any documentation the user uploads, and answer the user's question from it.
- **Reusable:** Anyone can clone the repo and run it on their own documents.

### Success criteria
| Metric | Target |
|---|---|
| Retrieval Recall@5 | Beat the BM25 baseline |
| Answer correctness (TechManualQA) | Measurably better than LLM-only (no retrieval) |
| Every answer cites a source | 100% |
| Demo runs end-to-end | Yes |
| Claude can clone, install, and answer a question from uploaded docs | Yes |

---

## How It Works

```
 PDF docs --> Extract text --> Split into --> Index (BM25 +
 (manuals,    (PyMuPDF)        chunks         embeddings)
 datasheets)                                       |
                                                   v
 User question ------------------------> Retrieve top-k --> (Rerank) --> LLM --> Answer + sources
```

1. **Ingest:** PDFs are converted to text, page by page.
2. **Chunk:** Text is split into small overlapping pieces (about a paragraph each).
3. **Index:** Each chunk is stored in a keyword index (BM25) and a vector index (embeddings).
4. **Retrieve:** When a question comes in, the most relevant chunks are found.
5. **Rerank (optional):** A second model re-orders the chunks for better precision.
6. **Generate:** The LLM writes an answer using only those chunks and cites them.

**When used with Claude,** Claude is the LLM. The tool handles steps 1-5 (reading the documents and finding the best passages) and prints them with their sources. Claude then reads those passages and writes the answer in step 6, so no separate API key is needed.

---

## Datasets

| Dataset | Description | Used for |
|---|---|---|
| **ElectricalElectronicsIR** (Hugging Face) | ~20,000 synthetic question-passage pairs (16k train / 2k val / 2k test) | Training and testing retrieval |
| **TechManualQA** | ~700 Q&A pairs from 20 technical manuals | End-to-end evaluation |
| **Datasheet PDFs** (via a metadatasheet PDF-parsing repo) | Real component datasheets | Demo document library |

Raw data is **not** stored in this repo. Run the download script (see below) to fetch it.

---

## Project Structure

Planned layout. Folders will fill in as the project progresses.

```
├── app/
│   └── streamlit_app.py      # Web interface
├── data/
│   ├── raw/                  # Downloaded PDFs & datasets (git-ignored)
│   └── processed/            # Extracted text & chunks (git-ignored)
├── notebooks/                # Experiments and analysis
├── docs_input/               # Drop your own PDFs here (git-ignored)
├── src/
│   ├── ask.py                # Command-line tool Claude runs to search docs
│   ├── ingest.py             # PDF -> text
│   ├── chunk.py              # Text -> chunks
│   ├── retrieve.py           # BM25 / embedding / hybrid search
│   ├── rerank.py             # Optional reranker
│   ├── generate.py           # LLM answer generation
│   └── evaluate.py           # Metrics
├── scripts/
│   └── download_data.py      # Fetches datasets
├── CLAUDE.md                 # Instructions Claude reads when it opens this repo
├── .env.example              # Template for API keys
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Getting Started (Download & Run)

Follow these steps to run the tool on your own computer.

### 1. Install the prerequisites
- [Python 3.10+](https://www.python.org/downloads/) (on Windows, check **"Add Python to PATH"** during install)
- [Git](https://git-scm.com/downloads)
- [VS Code](https://code.visualstudio.com/) (optional)

Confirm they are installed:
```bash
python --version
git --version
```

### 2. Clone the repository
```bash
git clone https://github.com/<your-username>/<RAGTAG-Document-Reader>.git
cd <RAGTAG-Document-Reader>
```

### 3. Create a virtual environment
A virtual environment keeps this project's packages separate from the rest of your system.

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
If you get a "running scripts is disabled" error, run this once and try again:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

`(.venv)` appears at the start of the terminal prompt when the environment is active.

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Add your API key
The answer-generation step requires an LLM API key.
1. Copy `.env.example` and rename the copy to `.env`
2. Open `.env` and add your key:
   ```
   LLM_API_KEY=your-key-here
   ```
**Do not commit your `.env` file.** It is already listed in `.gitignore`.

### 6. Download the data
```bash
python scripts/download_data.py
```

### 7. Build the search index
```bash
python src/ingest.py
```

### 8. Launch the app
```bash
streamlit run app/streamlit_app.py
```
The app opens in your browser at `http://localhost:8501`.

### Online demo
Link coming soon (Streamlit Community Cloud).

---

## Using with Claude

This is the main way the tool is meant to be used. Claude downloads the repo, searches the user's documents, and answers the question.

### What the user does
1. Start a session with Claude (e.g. Claude Code or the Claude app with code access).
2. Upload the documentation (PDF datasheets, manuals, procedures).
3. Ask Claude something like:
   > *"Clone https://github.com/<your-username>/<repo-name>, use it to search the documents I uploaded, and tell me the maximum operating temperature of the motor driver."*

### What Claude does
1. **Downloads and installs the tool:**
   ```bash
   git clone https://github.com/<your-username>/<RAGTAG-Document-Reader>.git
   cd <RAGTAG-Document-Reader>
   pip install -r requirements.txt
   ```
2. **Reads `CLAUDE.md`**, which explains how to run the tool.
3. **Searches the uploaded documents:**
   ```bash
   python src/ask.py --docs path/to/uploaded/files --question "max operating temperature of the motor driver" --top-k 5
   ```
4. **Gets back the best-matching passages**, each labeled with its file name and page number, for example:
   ```
   [1] DRV8825_datasheet.pdf, page 4 (score 0.87)
       Operating junction temperature range: -40°C to 150°C ...
   [2] ...
   ```
5. **Writes the answer** to the user's question using only those passages and cites the file and page.

If nothing relevant is found, Claude tells the user the answer is not in the provided documents instead of guessing.

---

## Using the Web App

1. Open the app.
2. (Optional) Upload your own PDF datasheet or manual.
3. Type a question in plain English.
4. Read the answer and check the **Sources** section, which lists the document and page each part of the answer came from.

**Tips for good questions**
- Name the part or system: *"LM358 max supply voltage"* works better than *"max voltage?"*
- Ask one thing at a time.
- If the answer says *"not found in the documents,"* the information is likely not in the loaded files.

---

## Evaluation

| Stage | Metric | Meaning |
|---|---|---|
| Retrieval | **Recall@k** | Was the correct passage in the top *k* results? |
| Retrieval | **MRR** | How highly was the correct passage ranked? |
| Answers | **Exact match / F1** | How close is the answer to the reference answer? |
| Answers | **Faithfulness** | Is the answer supported by the cited text? |

Results tables will be added as experiments are completed.

---

## Schedule

**Final deadline: Thursday, December 10, 2026**

| Date | Tasks | Owner | Status |
|---|---|---|---|
| by 11/03 | Proposal approved | Both | Done |
| Thu 12/03 | Repo setup, README, Python environment, `requirements.txt`, download datasets | Both | In progress |
| Fri 12/04 | PDF text extraction (PyMuPDF) and chunking | Nick | Not started |
| Fri 12/04 | Evaluation script (Recall@k, MRR) | Connor | Not started |
| Sat 12/05 | BM25 baseline retrieval | Connor | Not started |
| Sat 12/05 | Embedding retrieval (sentence-transformers) | Nick | Not started |
| Sun 12/06 | LLM answer generation with source citations | Nick | Not started |
| Sun 12/06 | Hybrid retrieval; compare all three methods | Connor | Not started |
| Mon 12/07 | Streamlit app connected to full pipeline | Nick | Not started |
| Mon 12/07 | End-to-end evaluation on TechManualQA | Connor | Not started |
| Mon 12/07 | `ask.py` command-line tool and `CLAUDE.md` instructions | Nick | Not started |
| Tue 12/08 | Test with Claude: fresh clone, uploaded PDFs, answer a question | Nick | Not started |
| Tue 12/08 | Deploy to Streamlit Community Cloud; stretch: reranker | Connor | Not started |
| Wed 12/09 | Final results, slides, report, repo cleanup | Both | Not started |
| **Thu 12/10** | **Final submission / presentation** | Both | Not started |

If the schedule slips, the stretch goals (reranker, embedding fine-tuning) are dropped first.

---

## Contributing (Team Workflow)

- `main` holds working, tested code only.
- Each team member works on their own branch (e.g. `nick-dev`, `connor-dev`).
- When a feature works, open a **Pull Request** into `main` and have your teammate review it.

```bash
git checkout main
git pull                      # get the latest changes
git checkout -b nick-dev      # create your branch (first time only)
# ...edit code...
git add .
git commit -m "Short description of what changed"
git push -u origin nick-dev
```

---

## Risks & Fallback Plan

| Risk | Mitigation |
|---|---|
| Messy PDF text (tables, multi-column layouts) | Start with text-only pages; handle tables later |
| Limited compute for fine-tuning | Use small embedding models; fine-tuning is a stretch goal |
| Tight timeline | Daily check-ins; drop stretch goals first |

**Fallback:** a text-only RAG technician assistant that answers from documents and lists its sources.

---

## Acknowledgments

- EGR 444 course staff, University of Rhode Island
- Creators of the ElectricalElectronicsIR and TechManualQA datasets
- Open-source tools: PyMuPDF, rank-bm25, sentence-transformers, Streamlit
