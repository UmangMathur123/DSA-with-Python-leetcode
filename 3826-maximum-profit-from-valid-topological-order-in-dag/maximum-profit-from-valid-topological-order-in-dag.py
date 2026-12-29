from typing import List


class Solution:

  def maxProfit(
      self, n: int, edges: List[List[int]], score: List[int]
  ) -> int:
    # Step 1: Har node ke prerequisites ka bitmask banao
    pre = [0] * n
    for u, v in edges:
      pre[v] |= 1 << u

    # Step 2: DP array initialize karo (-1 matlab unreachable state)
    total_states = 1 << n
    dp = [-1] * total_states
    dp[0] = 0  # Koi node process nahi hua

    # Step 3: Saare bitmask states iterate karo
    for state in range(total_states):
      if dp[state] == -1:
        continue

      # 1-based position multiplier (jitne nodes ho chuke + 1)
      pos = state.bit_count() + 1

      # Step 4: Har unvisited node v ko check karo
      for v in range(n):
        if (state >> v) & 1:  # Agar node v pehle hi process ho chuka hai
          continue

        # Check karo ki node v ke saare prerequisites current state mein hain ya nahi
        if (state & pre[v]) == pre[v]:
          next_state = state | (1 << v)
          dp[next_state] = max(dp[next_state], dp[state] + pos * score[v])

    return dp[total_states - 1]