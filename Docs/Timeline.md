
**Late October 2026: Proposal**

We proposed a RAG assistant that helps technicians find specs and procedures in technical documents. The plan was to compare keyword search, embedding search, and a hybrid, fine-tune an embedding model on the ElectricalElectronicsIR dataset, and host the app on Streamlit Community Cloud. The proposal was approved before the Nov 3 deadline.

**Nov 4, 2026: Repo created**

Nick created the GitHub repo and started on the folder layout. The first try at a configs folder was committed as an empty file instead of a folder, because Git doesn't track empty folders.

**Nov 9, 2026: Project structure**

Nick added placeholder files for MLflow tracking, notebooks, datasets, configs, data checking, and this log. There was no code yet. The MLflow file was never used and was removed later.

**November 12, 2026: Workshop and foundational idea**

 Nick and Connor led a peer workshop on searching technical documents with text vectors and cosine similarity. The goal was to compare two methods on a DC motor manual: TF-IDF, which matches keywords, and sentence embeddings (all-MiniLM-L6-v2), which match meaning. Classmates followed along in a Google Colab notebook that ran on CPU only. The group showed where keyword search works well and where meaning-based search does better, especially when a question uses different words than the manual. The workshop also gave peers a hands-on introduction to retrieval. This is the birth of the idea behind the group's RAGTAG technician assistant project.

**November 20, 2026: RAG research**

 Nick and Connor looked into specific RAG that exist and how they are alike/different. Documented these differences to see if we could pull the strengths and weaknesses from each one. We found that tuning will be a big challenge but we can find ways to optimize this (Chunking seems to be relevent).

 **November 23, 2026: Goals and discussion**

 Nick and Connor spoke about goals and what we want this project to look like. Talked about autotuner platforms, app developement, Streamlit and what the final product accomplishes. We did have to dial it back from image scanning since that was out of the scope of our current timeline but it could be something we come back to in the future

**Dec 1, 2026: nick-dev and connor-dev branches**

Nick started his own branch, nick-dev. The only change was turning the empty notebook into a valid blank notebook.

**Dec 3, 2026: First working RAG search**

Connor built the first working pipeline. It reads PDFs, splits them into chunks, finds the best chunks with TF-IDF and cosine similarity, and has FLAN-T5 write an answer from them. He added 10 sample service manuals (TCU-101 to TCU-110) for testing and moved all the settings into config.yaml.

Nick wrote the first full README on main, but it described files that didn't exist yet, so the docs and code didn't match.

**Dec 7, 2026: Switched to a Streamlit app**

We changed the plan from a command-line tool to a Streamlit web app that runs its own language model. Nick rewrote the README twice to match the new direction.

**Dec 8, 2026: Fine-tuned model and live app**

Connor reorganized the repo into src/ and added three scripts. train.py fine-tunes MiniLM on 16,000 electronics question/passage pairs. It took about 5 minutes on a GPU, and validation loss dropped from 0.0031 to 0.0020. evaluate.py compares five retrieval methods, and rag_semantic.py uses the fine-tuned model for search. We deployed app.py to Streamlit Community Cloud, and Nick added a dev container for Codespaces.

A few things broke along the way. Missing packages in requirements.txt crashed the cloud app with a pypdf error. The fine-tuned model was blocked by .gitignore, so the cloud app couldn't load it. We fixed both, and by the end of the night the app was live with both search methods working.

**Dec 9, 2026: Final README, technical report and presentation created**

We tested the hosted app and confirmed it works. Nick wrote the final README with the live app link and short setup steps. What's left is merging everything into main, adding scikit-learn and pyyaml back to requirements.txt, and recording the evaluation results.