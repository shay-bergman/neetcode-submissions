class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # init
        if len(edges) != n-1:
            return False
        par = [i for i in range(n)]
        rank = [1] * n
        comps = n

        # find
        def find(node):
            p = par[node]
            while p != par[p]:
                par[p] = par[par[p]]
                p = par[p]
            return p
        
        # union
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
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
        
        for n1, n2 in edges:
            if not union(n1, n2):
                return False
            else:
                comps -= 1
        return comps == 1






