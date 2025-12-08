from .graph_search import GraphSearch
from search import Graph, Path


class Beam(GraphSearch):
    def __init__(self, beam_width: int = 2):
        super().__init__()
        self.beam_width = beam_width
    
    def search(self, graph: Graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        if start_node is None:
            return Path([])

        current = [Path([start_node])]

        while current:
            successors: list[Path] = []
            for path in current:
                node = path.get_last()
                if node.name == goal:
                    return path
                for edge in node.edges:
                    neighbor = edge.destination
                    if neighbor in path.get_nodes():
                        continue
                    new_path = Path(path)
                    new_path.add_node(neighbor)
                    successors.append(new_path)

            if not successors:
                break

            successors.sort(key=lambda p: p.get_last().heuristic)
            current = successors[: self.beam_width]

            for p in current:
                if p.get_last().name == goal:
                    return p

        return Path([])