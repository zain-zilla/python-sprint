# baseline v1 scoring: 2/10
# + stopwords: 1/10
# + title boost x3: 7/10
from pathlib import Path
import json
from rag_v2 import retrieve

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
print(f"\nhit rate: {hits}/{len(golden)}")