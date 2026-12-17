"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        m = {node.val: Node(node.val)}
        dq = deque([node])
        head = None
        everInQueue = set()

        while len(dq) > 0:
            existingN = dq.popleft()
            replicaN = m[existingN.val]

            if not head: # first iteration
                head = replicaN

            for oldNb in existingN.neighbors:
                if oldNb.val not in everInQueue: # 要创建新node，再入队
                    newNb = Node(oldNb.val)
                    m[newNb.val] = newNb
                    dq.append(oldNb)
                    everInQueue.add(newNb.val)
                
                replicaN.neighbors.append(m[oldNb.val])
        return head