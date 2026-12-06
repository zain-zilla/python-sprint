import csv
from datetime import date
from pathlib import Path
from rag_v2 import ask, ask_gemini, retrieve, notes

MODELS = ["qwen3.5:4b", "llama3.2"]
JUDGE_MODEL = "gemini-flash-lite-latest"
LOG_FILE = Path("judge_log.csv")
QUESTIONS = [
    "what are the levels to learn ai engineering",
    "why is human in the loop necessary",
    "how can i make quick money using claude",
]
JUDGE_PROMPT = (
    "Grade ANSWER using only NOTE (1=wrong or made up, 5=accurate and grounded).\n"
    "Line 1: just a number 1 to 5. Line 2: one short reason.\n\n"
    "NOTE:\n{note}\n\nQUESTION: {question}\nANSWER: {answer}"
)
def parse_judge(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    score = int(lines[0]) if lines and lines[0].isdigit() else 0
    reason = lines[1] if len(lines) > 1 else ""
    return score, reason
if __name__ == "__main__":
    write_header = not LOG_FILE.exists()
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(["date", "question", "model", "judge_model", "temp", "score", "reason"])
        for q in QUESTIONS:
            best = retrieve(q)[0][1]
            note = notes[best][:3000]
            prompt = f"Answer in 2 sentences using only this note.\n\nNOTE:\n{note}\n\nQUESTION: {q}"
            print(f"\nQ: {q}")
            for m in MODELS:
                answer, _ = ask(prompt, m)
                j_prompt = JUDGE_PROMPT.format(note=note, question=q, answer=answer)
                j_text, _ = ask_gemini(j_prompt, JUDGE_MODEL, temperature=0)
                score, reason = parse_judge(j_text)
                print(f"  {m:<12} {score}/5  {reason}\n    ans: {answer[:140]}")
                writer.writerow([date.today().isoformat(), q, m, JUDGE_MODEL, 0, score, reason])