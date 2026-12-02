from pathlib import Path
import json
from rag_v2 import retrieve
import csv
from datetime import date
CHANGE = "fix ss plural + stopwords ai/has"
golden = json.loads(Path("golden.json").read_text(encoding="utf-8"))
print(f"loaded {len(golden)} golden questions")
hits = 0
for item in golden:
    top = retrieve(item["q"])
    names = [name for s, name in top]
    hit = item["note"] in names
    if hit:
        hits += 1
    print("HIT " if hit else "MISS", item["q"])
    if not hit:
        print(f"    want: {item['note']}")
        for s, name in top:
            print(f"    {s:>3} {name}")
print(f"\nhit rate: {hits}/{len(golden)}")
with open("eval_log.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([date.today().isoformat(), CHANGE, f"{hits}/{len(golden)}"])
print("logged to eval_log.csv")