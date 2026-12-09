from collections import defaultdict
from typing import List


class Solution:

  def matchReplacement(
      self, s: str, sub: str, mappings: List[List[str]]
  ) -> bool:
    # Store allowed character replacements in a dictionary of sets for O(1) lookup [00:15:52]
    mp = defaultdict(set)
    for old_char, new_char in mappings:
      mp[old_char].add(new_char)

    m = len(s)
    n = len(sub)

    # Slide a window of length n across string s [00:10:37]
    for i in range(m - n + 1):
      found = True

      for j in range(n):
        c1 = sub[j]  # Character from sub [00:21:00]
        c2 = s[i + j]  # Corresponding character from s [00:21:06]

        # If characters don't match directly and no valid mapping exists, break early [00:21:19]
        if c1 != c2 and c2 not in mp[c1]:
          found = False
          break

      if found:
        return True

    return False