from .branch_and_bound import BranchAndBound
from .best_first import BestFirst
from search import Graph, Path


class AStar(BranchAndBound):
    def __init__(self):
        super().__init__(True, True)

    def search(self, graph: Graph, start: str, goal: str) -> Path:
        from heapq import heappush, heappop

        dist = {name: float("inf") for name in graph.nodes}
        if goal not in graph.nodes:
            return Path([])
        dist[goal] = 0
        heap = [(0, goal)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            node = graph.get_node(u)
            for edge in node.edges:
                v = edge.destination.name
                nd = d + edge.weight
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

        inadmissible = any(graph.nodes[name].heuristic > dist[name] for name in graph.nodes)
        if inadmissible:
            return BestFirst().search(graph, start, goal)

        return super().search(graph, start, goal)