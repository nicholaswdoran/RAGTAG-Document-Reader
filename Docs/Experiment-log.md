**Initial chunking**
 subject to changes. initially began with 150 words chunks with 30 word overlap. Found solid results but inconsistent formatting. for example. the answer could be at the start of the paragraph and lead into something totally unrelated. conversly, the answer could be at the very end where the entire chunk leading up to it can be completely unrelated.

**Tuning chunking and word overlap**
hoping to make things more palatable and percise to relevant content, we lowered the chunks to 60 words with 10 word overlap. We found this to be more accurate and aligned with better results. More tuning in the future.

**Fine-tuning model**
reorganized the repo. Everything moved into src/ and the empty placeholder files were cleaned out and deleted. 3 New files created, train.py, evaluate.py and rag_semantic.py. training ran on a gpu and took ~5 minutes. validation loss reduced from 0.0031 to 0.0020 from epoch 1 to epoch 2. *need to increase to see if it can be reduced further. Expand dataset and documentation?*