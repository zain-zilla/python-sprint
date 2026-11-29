# rag_v1.py — RAG heartbeat (Track D, 29 Nov)
# Ask a question, find the most relevant note in my vault, let local Qwen answer from it.
# RAG = Retrieve (find the note) -> Augment (put it in the prompt) -> Generate (model answers)
# Rule: I type every code line myself and can explain it. Predict the output before running.

from pathlib import Path
import json
import urllib.request

VAULT = Path(r"C:\ai-stack\Zilla Vault\04 Sources")
MODEL = "qwen3.5:4b"


# ---------- 1. LOAD ----------
# Make an empty dictionary called notes.
# Loop over every .md file in VAULT (hint: VAULT.glob("*.md")).
# Save each file's text in notes, using the file name as the key.
# Print how many notes were loaded.
notes = {}
for file in VAULT.glob("*.md"):
    notes[file.name] = file.read_text(encoding="utf-8")
print(f"loaded {len(notes)} notes")

# ---------- 2. RETRIEVE ----------
# Write a function score(question, text) that returns
# how many words the question and the text share (hint: set(...) & set(...)).
# Ask the user for a question with input().
# Pick the note name with the highest score (hint: max(notes, key=...)).
# Print the best note's n
def score(question, text):
    q_words = set(question.lower().split())
    t_words = set(text.lower().split())
    return len(q_words & t_words)
question = input("ask your vault: ")
best = max(notes, key=lambda name: score(question, notes[name]))
print(f"best note: {best}")


# ---------- 3. AUGMENT + GENERATE ----------
# Build a prompt: "Answer using only this note." + the note text + the question.
# Send it to Ollama at http://localhost:11434/api/generate
# with {"model": MODEL, "prompt": prompt, "stream": False} as JSON.
# Print the "response" field from the reply.
prompt = f"Answer using only this note.\n\nNOTE:\n{notes[best]}\n\nQUESTION: {question}"
body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False}).encode()
req = urllib.request.Request("http://localhost:11434/api/generate",
                             data=body, headers={"contant-type": "application/json"})
with urllib.request.urlopen(req) as resp:
    print("\nAnswer:\n" + json.loads(resp.read())["response"])

