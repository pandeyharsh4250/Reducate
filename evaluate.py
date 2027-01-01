import sys, time
import pandas as pd, psutil

def summary(path):
    d = pd.read_csv(path)
    print(f"\n{path}")
    print(f"Accuracy: {d.correct.mean():.0%}")
    print(f"Made something up: {int(d.made_up.sum())} of {len(d)}")
    print(f"Average time: {d.seconds.mean():.1f} s")
    print(f"Peak memory (models + Python): {d.memory_gb.max():.2f} GB")

def run(mode):
    import requests
    from rag import Index, OLLAMA, REFUSAL
    qs = pd.read_csv("questions.csv").fillna("")
    if (qs.question == "").any():
        sys.exit("Fill in all 25 questions in questions.csv first.")
    index, rows = Index(), []
    for r in qs.itertuples():
        start = time.time()
        answer, hits = index.ask(r.question, mode)
        secs = time.time() - start
        refused = REFUSAL.lower().rstrip(".") in answer.lower()
        if r.type == "absent":
            correct, made_up = int(refused), int(not refused)
        else:
            keys = [k.strip().lower() for k in str(r.expected).split("|") if k.strip()]
            correct = int(bool(keys) and not refused and all(k in answer.lower() for k in keys))
            made_up = ""  # you judge this by reading the answer
        loaded = requests.get(OLLAMA + "/api/ps").json()["models"]
        mem = (sum(m["size"] for m in loaded) + psutil.Process().memory_info().rss) / 1e9
        rows.append(dict(id=r.id, type=r.type, question=r.question, expected=r.expected,
                         answer=answer, pages=" ".join(str(p) for p, _ in hits),
                         correct=correct, made_up=made_up,
                         seconds=round(secs, 2), memory_gb=round(mem, 2)))
        print(r.id, f"{secs:.1f}s")
    pd.DataFrame(rows).to_csv(f"results_{mode}.csv", index=False)
    print(f"\nNow open results_{mode}.csv, check every 'correct' value and fill every "
          f"'made_up' (1 or 0). Then run: python evaluate.py summary results_{mode}.csv")

if __name__ == "__main__":
    if sys.argv[1:2] == ["summary"]:
        d = pd.read_csv(sys.argv[2])
        if d.made_up.isna().any():
            sys.exit("Fill in every made_up cell first.")
        summary(sys.argv[2])
    else:
        run(sys.argv[1] if len(sys.argv) > 1 else "hybrid")
