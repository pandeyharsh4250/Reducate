# One-page note: CampusQA

**What I built:** A question-answering assistant over the AICTE AI & Data Science model curriculum (157 pages) that runs on my Windows laptop and shows the pages it used.

**Result:** 20/25 with hybrid search (19/25 with meaning search alone), 20.9 s average per answer, 2.88 GB model and Python memory, 2 made-up answers.

**Tools used**
- Ollama with qwen3.5:2b (answers) and nomic-embed-text (search)
- Python, Streamlit, pypdf, rank-bm25, NumPy, pandas, psutil
- NIRF 2025 rankings for the university list
- Claude (AI assistant): wrote the code, drafted the test questions, marked the answers, built the university list and drafted this note. I installed and ran the project on my laptop.

**Time spent:** 4 hours

**Limits:** slow answers, weak on semester tables and text split across pages, and a small test set run once.

**What I would build in week one with you**
1. Fix chunking across page breaks and extract tables properly.
2. Rerun the 25 questions and add more, written by other people.
3. Reduce response time and measure it again.
4. Try it on one university's own syllabus and collect feedback from a few users.
