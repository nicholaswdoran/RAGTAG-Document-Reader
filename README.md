# ML-Final-Project
The purpose of this Project is to make something using ML and Advanced optimization methods to create a Retrieval Augmented Generation. This idea is that a program can read documentation for building systems for technicians and the tech can search for questions and processes that exist within that documentation. LLM for independent thinking.

HOW TO RUN
Create and activate Venv
python -m venv .venv
/File_Location/activate.bat

Train Model: python src/train.py
Evaluate Model: python src/evaluate.py
Run TFIDF Rag: python src/rag_search.py documents
Run LLM RAG: python src/rag_semantic.py documents