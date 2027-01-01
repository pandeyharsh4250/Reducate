# CampusQA: private on-device syllabus assistant (Windows)

Answers questions about a PDF using a small model on your own laptop, with page numbers and passages.

## Setup (internet needed once; download time depends on your connection)
1. Install Python 3.14 and Ollama (ollama.com).
2. Download the [AICTE AI&DS curriculum](https://aicte.gov.in/sites/default/files/CS%20(AIDS).pdf) into this folder as `document.pdf`.
3. Open Command Prompt in this folder and run:

       ollama pull qwen3.5:2b
       ollama pull nomic-embed-text
       py -3.14 -m venv .venv
       .venv\Scripts\activate
       pip install -r requirements.txt
       streamlit run app.py --server.address localhost --browser.gatherUsageStats false

The first start takes longer while the PDF is indexed.

## Test
    python evaluate.py semantic
    python evaluate.py hybrid

## Results
See [EVALUATION.md](EVALUATION.md), [UNIVERSITY_SCORING.md](UNIVERSITY_SCORING.md) and [ONE_PAGE_NOTE.md](ONE_PAGE_NOTE.md).

Demo video: https://drive.google.com/drive/folders/1FICc1EInupHPSFRU3OldxMej5FBQLfpH?usp=drive_link
