class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        # INIT
        par = list(range(n))
        rank = [1] * n
        components = n

        def find(node):
            p = par[node]
            while p != par[p]:
                par[p] = par[par[p]]
                p = par[p]
            return p
        
        def union(node1, node2):
            p1, p2 = find(node1), find(node2)
            if p1 == p2:
                return False
            if rank[p1] > rank[p2]:
                par[p2] = p1
            elif rank[p2] > rank[p1]:
                par[p1] = p2
            else:
                par[p2] = p1
                rank[p1] += 1
            return True
        
        for node1, node2 in edges:
            if union(node1, node2):
                components -= 1
    
        return components
