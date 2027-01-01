import os, re, hashlib, pickle
import numpy as np, requests
from pypdf import PdfReader
from rank_bm25 import BM25Okapi

OLLAMA = "http://127.0.0.1:11434"
LLM = os.getenv("LLM_MODEL", "qwen3.5:2b")
EMB = "nomic-embed-text"
REFUSAL = "Not found in the document."

def post(path, body):
    r = requests.post(OLLAMA + path, json=body, timeout=600)
    r.raise_for_status()
    return r.json()

def embed(texts):
    out = []
    for i in range(0, len(texts), 16):
        out += post("/api/embed", {"model": EMB, "input": texts[i:i+16]})["embeddings"]
    v = np.array(out, dtype=np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def tokens(t):
    return re.findall(r"\w+", t.lower())

class Index:
    def __init__(self, pdf="document.pdf", size=900, overlap=150):
        data = open(pdf, "rb").read()
        key = hashlib.md5(data + f"{size}-{overlap}-{EMB}".encode()).hexdigest()
        cache = f"index_{key}.pkl"
        if os.path.exists(cache):
            self.chunks, self.vec = pickle.load(open(cache, "rb"))
        else:
            self.chunks = []
            for n, page in enumerate(PdfReader(pdf).pages, 1):
                text = " ".join((page.extract_text() or "").split())
                for s in range(0, len(text), size - overlap):
                    self.chunks.append((n, text[s:s+size]))
            if not self.chunks:
                raise ValueError("No text found. Use a PDF with selectable text, not a scan.")
            self.vec = embed(["search_document: " + c for _, c in self.chunks])
            pickle.dump((self.chunks, self.vec), open(cache, "wb"))
        self.bm25 = BM25Okapi([tokens(c) for _, c in self.chunks])

    def search(self, q, mode="hybrid", k=4):
        sem = np.argsort(-(self.vec @ embed(["search_query: " + q])[0]))
        if mode == "semantic":
            ids = sem[:k]
        else:  # reciprocal rank fusion of meaning search and keyword search
            kw = np.argsort(-self.bm25.get_scores(tokens(q)))
            score = {}
            for ranking in (sem, kw):
                for rank, i in enumerate(ranking[:30]):
                    score[i] = score.get(i, 0) + 1 / (60 + rank)
            ids = sorted(score, key=score.get, reverse=True)[:k]
        return [self.chunks[i] for i in ids]

    def ask(self, q, mode="hybrid"):
        hits = self.search(q, mode)
        context = "\n\n".join(f"[Page {p}] {t}" for p, t in hits)
        system = ("Answer only from the passages. Cite the page like (page 12). "
                  f"If the passages do not contain the answer, reply exactly: {REFUSAL}")
        res = post("/api/chat", {
            "model": LLM, "stream": False, "think": False,
            "options": {"temperature": 0, "num_ctx": 4096, "num_predict": 300},
            "messages": [{"role": "system", "content": system},
                         {"role": "user", "content": f"Passages:\n{context}\n\nQuestion: {q}"}]})
        return res["message"]["content"].strip(), hits
