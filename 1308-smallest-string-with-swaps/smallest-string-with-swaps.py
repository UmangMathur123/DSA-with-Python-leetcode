from collections import defaultdict
from typing import List


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
    n = len(s)
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
      if x == parent[x]:
        return x
      parent[x] = find(parent[x])  # Path compression
      return parent[x]

    def union(x: int, y: int) -> None:
      x_parent = find(x)
      y_parent = find(y)

      if x_parent == y_parent:
        return

      if rank[x_parent] > rank[y_parent]:
        parent[y_parent] = x_parent
      elif rank[x_parent] < rank[y_parent]:
        parent[x_parent] = y_parent
      else:
        parent[x_parent] = y_parent
        rank[y_parent] += 1

    # Step 1: Sabhi swappable pairs ka union karein
    for u, v in pairs:
      union(u, v)

    # Step 2: Har index ko uske root parent ke hisaab se group karein
    mp = defaultdict(list)
    for i in range(n):
      root = find(i)
      mp[root].append(i)

    # Step 3: Har group ke characters ko sort karke wapas assign karein
    res = list(s)  # Python mein strings immutable hoti hain, isliye list banayi
    for indices in mp.values():
      chars = [res[idx] for idx in indices]
      chars.sort()

      for k, idx in enumerate(indices):
        res[idx] = chars[k]

    return "".join(res)