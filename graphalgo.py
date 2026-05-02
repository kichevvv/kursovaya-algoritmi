class KuhnAlgorithm:
    def __init__(self, graph):
        self.graph = graph
        self.match = [-1] * graph.right_count
        self.visited = [False] * graph.left_count

    def try_kuhn(self, v):
        if self.visited[v]:
            return False
        self.visited[v] = True
        
        for to in self.graph.adj[v]:
            if self.match[to] == -1 or self.try_kuhn(self.match[to]):
                self.match[to] = v
                return True
        return False

    def find_maximum_matching(self):
        self.match = [-1] * self.graph.right_count
        
        used = [False] * self.graph.left_count
        for i in range(self.graph.left_count):
            for to in self.graph.adj[i]:
                if self.match[to] == -1:
                    self.match[to] = i
                    used[i] = True
                    break
                    
        for i in range(self.graph.left_count):
            if not used[i]:
                self.visited = [False] * self.graph.left_count
                self.try_kuhn(i)
                
        result = []
        for right_v, left_v in enumerate(self.match):
            if left_v != -1:
                result.append((left_v, right_v))
        return result
