from .graph_search import GraphSearch
from search import Graph, Path
from queue import PriorityQueue

class BranchAndBound(GraphSearch):
    def __init__(self, use_extended_list = False, use_heuristic = False):
        super().__init__()
        self.use_extended_list = use_extended_list
        self.use_heuristic = use_heuristic
        
    def search(self, graph: Graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        if start_node is None:
            return Path([])

        from heapq import heappush, heappop
        counter = 0
        heap = []

        start_path = Path([start_node])
        start_g = 0
        start_f = start_g + (start_path.get_heuristic() if self.use_heuristic else 0)
        heappush(heap, (start_f, counter, start_path, start_g))
        counter += 1

        closed: dict[str, int] = {}

        while heap:
            priority, _, path, g_cost = heappop(heap)
            node = path.get_last()

            if self.use_extended_list and node.name in closed and g_cost > closed[node.name]:
                continue

            if node.name == goal:
                return path

            if self.use_extended_list:
                prev = closed.get(node.name)
                if prev is None or g_cost < prev:
                    closed[node.name] = g_cost

            for edge in node.edges:
                neighbor = edge.destination
                if neighbor in path.get_nodes():
                    continue

                new_g = g_cost + edge.weight
                new_path = Path(path)
                new_path.get_nodes().append(neighbor)

                f_cost = new_g + (neighbor.heuristic if self.use_heuristic else 0)
                heappush(heap, (f_cost, counter, new_path, new_g))
                counter += 1

        return Path([])