from rag_v2 import ask, ask_gemini, retrieve, notes

MODELS = ["qwen3.5:4b", "llama3.2"]
QUESTIONS = [
    "what are the levels to learn ai engineering",
    "why is human in the loop necessary",
    "how can i make quick money using claude",
]

for q in QUESTIONS:
    best = retrieve(q)[0][1]
    prompt = f"Answer in 2 sentences using only this note.\n\nNOTE:\n{notes[best][:3000]}\n\nQUESTION: {q}"
    print(f"\nQ: {q}")
    for m in MODELS:
        answer, secs = ask(prompt, m)
        print(f"  {m:<12} {secs:5.1f}s  {answer[:150]}")
    answer, secs = ask_gemini(prompt)
    print(f"  {'gemini':<12} {secs:5.1f}s  {answer[:150]}")