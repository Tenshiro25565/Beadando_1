from .graph_search import GraphSearch
from search import Graph, Path


class BestFirst(GraphSearch):
    """Greedy best-first search using node heuristic only (no path cost)."""
    def search(self, graph: Graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        if start_node is None:
            return Path([])

        from heapq import heappush, heappop
        counter = 0
        heap = []

        start_path = Path([start_node])
        start_key = ''.join(n.name for n in start_path.get_nodes())
        heappush(heap, (start_node.heuristic, start_key, counter, start_path))
        counter += 1

        visited = set()

        while heap:
            _, _, _, path = heappop(heap)
            node = path.get_last()
            if node.name == goal:
                return path

            if node.name in visited:
                continue
            visited.add(node.name)

            neighbors = sorted((edge.destination for edge in node.edges), key=lambda n: (n.heuristic, n.name))
            for neighbor in neighbors:
                if neighbor in path.get_nodes():
                    continue
                new_path = Path(path)
                new_path.add_node(neighbor)
                path_key = ''.join(n.name for n in new_path.get_nodes())
                heappush(heap, (neighbor.heuristic, path_key, counter, new_path))
                counter += 1

        return Path([])