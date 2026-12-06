"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        cloneMap = {node: Node(node.val)}
        q = deque()
        q.append(node)
        while q:
            for _ in range(len(q)):
                curr = q.popleft()
                for n in curr.neighbors:
                    if not n in cloneMap:
                        cloneMap[n] = Node(n.val)
                        q.append(n)
                    cloneMap[curr].neighbors.append(cloneMap[n])
        return cloneMap[node]
        