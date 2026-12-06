from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)
        
        # 1. Build graph and count degrees
        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1
            
        # 2. Find the starting node
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break
                
        # 3. Hierholzer's Algorithm (Iterative DFS to avoid recursion limit)
        stack = [start_node]
        path = []
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        # 4. Reconstruct pairs from the reversed node path
        path.reverse()
        result = []
        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])
            
        return result
