# Python sprint (Track D)

Daily Python practice on real projects, 45 minutes a day, 28 Nov – 22 Dec 2026.

## Day 1: basics + n8n node lister
- `day01_basics.py`: variables, lists, dictionaries, loops.
- `list_nodes.py`: reads an n8n workflow export and lists its nodes and their types.

```
python list_nodes.py sample_workflow.json
```

**What it shows:** reading a file, parsing JSON into dicts and lists, looping, string formatting, and taking a file name from the command line.

## Your turn (day 1 exercises)
1. Print how many nodes are triggers (their type contains `Trigger`).
2. Count the nodes by type with a dictionary, e.g. `{"httpRequest": 1, "gmail": 1}`.
3. Run it on every `.json` file in a folder (hint: `Path("..\\import").glob("*.json")`).

## Week 4: tests for the LLM judge
- `test_llm_judge.py`: 3 pytest tests for `parse_judge()` (normal reply, empty reply, reply with no number first).
```
python -m pytest -v
```
**Why:** an unparseable judge reply scores 0 on purpose, so bad formats show up in the log instead of being guessed.