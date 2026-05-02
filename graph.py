class BipartiteGraph:
    def __init__(self, left_count, right_count):
        self.left_count = left_count
        self.right_count = right_count
        self.adj = [[] for _ in range(left_count)]

    def add_edge(self, u, v):
        if u < self.left_count and v < self.right_count:
            self.adj[u].append(v)
            
    def clear(self):
        self.adj = [[] for _ in range(self.left_count)]
