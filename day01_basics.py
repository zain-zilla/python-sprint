"""
Track D - Python day 1: variables, lists, dictionaries, loops.

Run it:   python day01_basics.py
Then change a value, run again, and watch what changes.
"""

# 1. VARIABLES: a name that points to a value
name = "Zillax"           # str   (text)
sessions_per_week = 5    # int   (whole number)
minutes = 45.0           # float (decimal number)
is_learning = True       # bool  (True or False)

print("1. Variables")
print(name, "codes", sessions_per_week, "days a week,", minutes, "minutes each")
print(type(name), type(sessions_per_week), type(minutes), type(is_learning))
# f-string: put variables inside text with { }
print(f"Total per week: {sessions_per_week * minutes} minutes")

# 2. LISTS: an ordered collection, written with [ ]
print("\n2. Lists")
tools = ["n8n", "Ollama", "Unity", "Bitwig","blender"]
print(tools[0])            # first item (counting starts at 0)
print(tools[-1])           # last item
print(len(tools))          # how many items
tools.append("Obsidian")   # add one to the end
print(tools)

# 3. DICTIONARIES: key -> value pairs, written with { }
print("\n3. Dictionaries")
node = {
    "name": "Every 15 minutes",
    "type": "n8n-nodes-base.scheduleTrigger",
    "typeVersion": 1.4,
}
print(node["type"])                    # look up a value by its key
print(node.get("notes", "no notes"))   # .get() = safe lookup with a default
node["disabled"] = False               # add a new key
print(list(node.keys()))

# 4. LOOPS: do something for each item
print("\n4. Loops")
for tool in tools:
    print("-", tool)

for i, tool in enumerate(tools, start=1):   # enumerate gives a counter too
    print(i, tool)

# 5. A LIST OF DICTIONARIES = the shape of "nodes" in an n8n workflow file
print("\n5. List of dicts")
nodes = [
    {"name": "Every 15 minutes", "type": "n8n-nodes-base.scheduleTrigger"},
    {"name": "Check website status", "type": "n8n-nodes-base.httpRequest"},
    {"name": "Email: site down", "type": "n8n-nodes-base.gmail"},
]
for n in nodes:
    short_type = n["type"].split(".")[-1]   # "n8n-nodes-base.gmail" -> "gmail"
    print(f"{n['name']:<25} {short_type}")
