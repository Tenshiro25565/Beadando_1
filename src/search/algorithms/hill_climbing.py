from .graph_search import GraphSearch
from search import Graph, Path


class HillClimbing(GraphSearch):
    def search(self, graph: Graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        if start_node is None:
            return Path([])

        path = Path([start_node])

        while True:
            node = path.get_last()
            if node.name == goal:
                return path

            candidates = [edge.destination for edge in node.edges if edge.destination not in path.get_nodes()]
            if not candidates:
                break

            next_node = min(candidates, key=lambda n: n.heuristic)
            path.add_node(next_node)

        return Path([])