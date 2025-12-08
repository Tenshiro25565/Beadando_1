"""Compare expected paths in tests/resources/graphs.json with algorithm outputs.

Outputs a brief table to stdout and writes a JSON report to
scripts/compare_report.json.

Usage:
    python scripts/compare_graph_results.py

This script imports the test registry at tests.algorithm_registry to reuse the
same algorithm instances used by the tests.
"""
import json
import sys
from pathlib import Path

# Ensure project root and src are importable when run from project root.
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from search.graph import Graph, Node, Path as GraphPath
from tests.algorithm_registry import get_algorithm


def build_graph(graph_data: dict) -> Graph:
    g = Graph()
    for n in graph_data.get("nodes", []):
        g.add_node(Node(n))
    for e in graph_data.get("edges", []):
        g.add_edge(e["source"], e["target"], e.get("weight", 0))
    if "heuristic" in graph_data and graph_data["heuristic"] is not None:
        g.set_heuristics(graph_data["heuristic"])
    return g


def path_to_str(path: GraphPath) -> str:
    return "".join(node.name for node in path.get_nodes())


def compare_graphs(graphs_json_path: Path):
    data = json.loads(graphs_json_path.read_text())
    report = []
    all_ok = True

    for graph_data in data:
        graph_id = graph_data.get("graphId")
        start = graph_data.get("start")
        goal = graph_data.get("goal")
        g = build_graph(graph_data)

        expected_paths = graph_data.get("expectedPaths", {})
        for algorithm_name, expected_str in expected_paths.items():
            alg = get_algorithm(algorithm_name)
            result = None
            try:
                result = alg.search(g, start, goal)
            except Exception as e:
                ok = False
                actual = None
                error = repr(e)
            else:
                actual = path_to_str(result)
                ok = actual == expected_str
                error = None

            all_ok = all_ok and ok
            report.append({
                "graphId": graph_id,
                "algorithm": algorithm_name,
                "expected": expected_str,
                "actual": actual,
                "ok": ok,
                "error": error,
            })

    return all_ok, report


def main():
    graphs_path = ROOT / "tests" / "resources" / "graphs.json"
    if not graphs_path.exists():
        print(f"Missing graphs.json at {graphs_path}")
        sys.exit(2)

    all_ok, report = compare_graphs(graphs_path)

    # print a concise summary
    ok_count = sum(1 for r in report if r["ok"])
    total = len(report)
    print(f"Matched {ok_count}/{total} algorithm results")

    # print per-graph failures
    failures = [r for r in report if not r["ok"]]
    if failures:
        print("Failures:")
        for f in failures:
            print(f" - {f['graphId']} {f['algorithm']}: expected={f['expected']} actual={f['actual']} error={f['error']}")

    out_path = ROOT / "scripts" / "compare_report.json"
    out_path.write_text(json.dumps(report, indent=2))
    print(f"Wrote report to {out_path}")

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
