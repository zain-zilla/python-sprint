"""
List the nodes in an n8n workflow export (.json file).

Usage:
    python list_nodes.py sample_workflow.json
    python list_nodes.py ..\\import\\website-uptime-monitor.json
"""
import json
import sys
from pathlib import Path


def load_workflow(path):
    """Open a workflow file and return it as a Python dict."""
    text = Path(path).read_text(encoding="utf-8")  # utf-8 matters on Windows
    data = json.loads(text)                        # JSON text -> dicts and lists
    if isinstance(data, list):                     # some exports are a list
        data = data[0]
    return data


def short_type(node_type):
    """'n8n-nodes-base.httpRequest' -> 'httpRequest'"""
    return node_type.split(".")[-1]


def main():
    if len(sys.argv) < 2:                          # no file name given
        print("Usage: python list_nodes.py path/to/workflow.json")
        sys.exit(1)

    target = Path(sys.argv[1])
    if target.is_dir():
        files = sorted(target.glob("*.json"))
    else:
        files = [target]
    for path in files:
        print("=" * 40)
        workflow = load_workflow(path)
        nodes = workflow.get("nodes", [])

        print(f"Workflow: {workflow.get('name', '(no name)')}")
        print(f"Nodes: {len(nodes)}\n")
        trigger_count = 0
        type_counts = {}

        for i, node in enumerate(nodes, start=1):
            print(f"{i:>2}. {node['name']:<30} {short_type(node['type'])}")
            if "Trigger" in node["type"]:
                trigger_count += 1
            t = short_type(node["type"])
            if t in type_counts:
                    type_counts[t] += 1
            else:
                type_counts[t] = 1
            

        print(f"\nTrigger nodes: {trigger_count}")
        print("\nBy type:")
        for t, count in type_counts.items():
            print(f" {t:<20} {count}")

if __name__ == "__main__":   # run main() only when this file is run directly
    main()
