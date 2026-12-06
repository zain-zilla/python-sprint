# rag_v1.py — RAG heartbeat (Track D, 29 Nov)
# Ask a question, find the most relevant note in my vault, let local Qwen answer from it.
# RAG = Retrieve (find the note) -> Augment (put it in the prompt) -> Generate (model answers)
# Rule: I type every code line myself and can explain it. Predict the output before running.

from pathlib import Path
import json
import urllib.request
import string
import os
from dotenv import load_dotenv
import time
import urllib.error
import requests

VAULT = Path(r"C:\ai-stack\Zilla Vault\04 Sources")
load_dotenv()
MODEL = os.getenv("MODEL", "qwen3.5:4b")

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
STOPWORDS = {"the", "a", "an", "is", "are", "was", "what", "how", "why",
             "i", "me", "my", "you", "to", "of", "in", "on", "for", "and",
             "or", "do", "can", "it", "this", "that", "these", "with", "be", "ai", "has"}
def normalize(word):
    word = word.lower().strip(string.punctuation)
    if word in STOPWORDS:
        return ""
    word = word.replace("-", "")
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        word = word[:-1]
    return word
def to_words(text):
    return {normalize(w) for w in text.split()} - {""}
def score(question, text, name=""):
    q_words = to_words(question)
    t_words = to_words(text)
    title_words = to_words(name.replace(".md", "").replace("-", " "))
    return len(q_words & t_words) + 3 * len(q_words & title_words)
def retrieve(question, k=3):
    scored = [(score(question, text, name), name) for name, text in notes.items()]
    scored.sort(reverse=True)
    return scored[:k]
def ask(prompt, model):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "think": False}).encode()
    req = urllib.request.Request("http://localhost:11434/api/generate",
                                 data=body, headers={"Content-Type": "application/json"})
    for attempt in range(3):
        try:
            start = time.time()
            with urllib.request.urlopen(req, timeout=120) as resp:
                reply = json.loads(resp.read())
            return reply["response"], time.time() - start
        except urllib.error.URLError:
            print(f"Ollama not reachable (try {attempt + 1} of 3). Is it running?")
            time.sleep(3)
    return "(no answer: start Ollama and try again)", 0
def ask_gemini(prompt, model="gemini-flash-lite-latest", temperature=None):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "(no answer: set GEMINI_API_KEY in .env)", 0
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    headers = {"x-goog-api-key": api_key, "Content-Type": "application/json"}
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    if temperature is not None:
        body["generationConfig"] = {"temperature": temperature}
    start = time.time()
    resp = requests.post(url, headers=headers, json=body, timeout=60)
    resp.raise_for_status()
    reply = resp.json()
    return reply["candidates"][0]["content"]["parts"][0]["text"], time.time() - start
if __name__ == "__main__":
    question = input("ask your vault: ")
    results = retrieve(question)
    for s, name in results:
        print(f"  {s:>3}  {name}")
    best = results[0][1]
    if results[0][0] < 3:
        print("\nAnswer:\nnot in my notes")
        raise SystemExit

    # ---------- 3. AUGMENT + GENERATE ----------
    # Build a prompt: "Answer using only this note." + the note text + the question.
    # Send it to Ollama at http://localhost:11434/api/generate
    # with {"model": MODEL, "prompt": prompt, "stream": False} as JSON.
    # Print the "response" field from the reply.
    prompt = (
        "You answer questions using ONLY the note below.\n"
        "If the note does not answer the question, reply exactly: not in my notes\n"
        f"Otherwise, answer briefly and end with: Source: {best}\n\n"
        f"NOTE ({best}):\n{notes[best][:6000]}\n\n"
        f"QUESTION: {question}"
    )
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False, "think": False}).encode()
    req = urllib.request.Request("http://localhost:11434/api/generate",
                                data=body, headers={"Content-Type": "application/json"})
   
    try:
        with urllib.request.urlopen(req) as resp:
            reply = json.loads(resp.read())
            print("\nAnswer:\n" + reply["response"])
    except urllib.error.HTTPError as e:
        print("Ollama error:", e.read().decode())