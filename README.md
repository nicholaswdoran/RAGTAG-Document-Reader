# RAGTAG Document Reader

Give operators the ability to search your technical documents and answer questions from them, with the page number to prove it.

Built by Nick Doran and Connor Valdez for EGR 444 at the University of Rhode Island.

## What you get

Say you have a stack of datasheets for a lab, or a 300-page service manual for a project. Normally you'd ask Claude a question and hope it remembers the right spec. With this installed, Claude actually searches your PDFs first, pulls out the passages that answer your question, and answers from those. Every answer comes with the file name and page, so you can check it yourself.

You can ask things like:

- "What's the max supply voltage on the LM358?"
- "What torque do the terminal block screws need?"
- "What's the operating temperature range of the DRV8825?"

If the answer isn't in your documents, Claude will tell you that instead of guessing.

Under the hood it's a RAG (retrieval-augmented generation) tool. It reads your PDFs, splits them into small chunks, and searches them two ways at once: by keywords (good for part numbers and exact specs) and by meaning (so "max temp" still finds "operating junction temperature"). Claude only sees the best few chunks and writes the answer from them.

## Before you start

You need:

- **Claude Code**, or another Claude setup that can run commands on your computer. The normal Claude chat can't run this tool.
- **Python 3.10 or newer.** On Windows, check the box that says "Add Python to PATH" when you install it.
- **Git.**
- A few PDFs you want to search. Datasheets and manuals work best.

Open a terminal (PowerShell on Windows, Terminal on Mac) and check that Python and Git are there:

```bash
python --version
git --version
```

You should see version numbers for both. If you get "command not found," install whichever one is missing and open a new terminal.

## The quick way: let Claude install it

If you just want to try it, you don't have to set anything up yourself. Start Claude Code, put your PDFs in a folder, and paste this in:

> Clone https://github.com/nicholaswdoran/RAGTAG-Document-Reader, install it, then use it to search the PDFs in my `docs` folder and tell me the max supply voltage of the LM358.

Claude will clone the repo, install what it needs, read the `CLAUDE.md` file to learn how the tool works, and run the search. That's it.

The downside is Claude starts from scratch every session. If you want it installed for good, follow the steps below.

## Installing it for good

### Step 1: Download the repo

Pick somewhere easy to find, like your Documents folder, and clone it there:

```bash
cd Documents
git clone https://github.com/nicholaswdoran/RAGTAG-Document-Reader.git
cd RAGTAG-Document-Reader
```

**Check:** run `ls` (Mac) or `dir` (Windows). You should see `README.md`, `requirements.txt`, and a `src` folder.

### Step 2: Make a virtual environment

This keeps the tool's packages separate from everything else on your computer, so nothing breaks.

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Mac/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Check:** your prompt should now start with `(.venv)`.

If PowerShell says "running scripts is disabled on this system," run this once and then try the activate command again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Step 3: Install the packages

```bash
pip install -r requirements.txt
```

This can take a few minutes the first time because it downloads the embedding model's libraries.

**Check:** the last line should say something like `Successfully installed ...` with no red errors.

### Step 4: Try a search yourself

Before handing it to Claude, make sure it works. Put a PDF or two in the `docs_input` folder, then run:

```bash
python src/ask.py --docs docs_input --question "maximum supply voltage" --top-k 3
```

**Check:** you should get back a few numbered passages, each with a file name and page, like this:

```
[1] LM358_datasheet.pdf, page 4 (score 0.87)
    Supply voltage, VCC ... 32 V ...
[2] ...
```

If you see that, the tool works. The first run on a new folder is slower because it has to read and index the PDFs.

### Step 5: Tell Claude where the tool is

Claude Code reads a file called `CLAUDE.md` at the start of every session. There's one inside this repo that explains how to use the tool, but Claude only sees it when you're working in this folder. To make Claude use the tool from anywhere, add a note to your personal `CLAUDE.md`.

Find (or create) this file:

- Windows: `C:\Users\<your name>\.claude\CLAUDE.md`
- Mac/Linux: `~/.claude/CLAUDE.md`

Add these lines, with your actual path:

```
## Document search tool
When I ask about specs or procedures in my PDFs, use the RAGTAG tool at
C:\Users\<your name>\Documents\RAGTAG-Document-Reader
Activate its .venv, then run src/ask.py --docs <folder> --question "<question>".
Answer only from the passages it returns and cite the file and page.
```

**Check:** open a new Claude Code session in any folder and ask, "What document search tool do you have?" Claude should describe this one.

### Step 6: Use it

Now just ask Claude normal questions and point it at your documents:

> Search the PDFs in my EGR lab folder. What's the dropout voltage on the LM7805?

Claude runs the search, reads the passages, and answers with the source. If you want to double check, open the PDF to the page it gives you.

## Getting good answers

- **Name the part.** "LM358 max supply voltage" works much better than "max voltage?"
- **Ask one thing at a time.** Two questions in one usually gets you half an answer.
- **"Not found" usually means not found.** If Claude says the answer isn't in your documents, it's probably not in there. Try adding the right datasheet.
- **Scanned PDFs won't work.** If you can't highlight the text in a PDF, it's an image, and the tool can't read it.
- **Tables can come out messy.** Specs buried in big tables or two-column layouts sometimes get scrambled. If an answer looks off, check the page.

## Optional: the web app

If you want to use it without Claude, there's also a simple web app. You'll need an API key for a language model for this one, since Claude isn't writing the answers.

Copy `.env.example`, rename the copy to `.env`, and put your key in:

```
LLM_API_KEY=your-key-here
```

Never commit your `.env` file. It's already in `.gitignore`.

Then run:

```bash
streamlit run app/streamlit_app.py
```

It opens in your browser at `http://localhost:8501`. Upload a PDF, type a question, and check the Sources section under the answer.

## If something goes wrong

**`python` isn't recognized (Windows):** Python wasn't added to PATH. Reinstall it and check the "Add Python to PATH" box, or try `py` instead of `python`.

**`pip install` fails:** make sure `(.venv)` is showing in your prompt. If it isn't, redo the activate command from Step 2. Then try `python -m pip install --upgrade pip` and install again.

**The search returns nothing useful:** check that your PDFs are actually in the folder you passed to `--docs`, and that they're real text PDFs, not scans.

**Claude doesn't use the tool:** make sure the path in your `CLAUDE.md` is correct and start a fresh Claude Code session. You can also just tell it directly: "Use the RAGTAG tool to search my docs."

## What's in the repo

```
src/ask.py          the search tool Claude runs
src/ingest.py       pulls text out of PDFs
src/chunk.py        splits text into small pieces
src/retrieve.py     keyword, meaning-based, and hybrid search
src/generate.py     writes answers (web app only)
app/                the web app
docs_input/         drop your own PDFs here
CLAUDE.md           instructions Claude reads in this folder
requirements.txt    packages to install
```

## Credits

Made by Nick Doran and Connor Valdez for EGR 444 at URI. Search models were trained and tested with the ElectricalElectronicsIR and TechManualQA datasets. Built with PyMuPDF, rank-bm25, sentence-transformers, and Streamlit.