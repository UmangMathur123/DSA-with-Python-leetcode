from typing import List


class Solution:
  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)

    def runs(arr: List[int]) -> List[int]:
      r = [1, 2]
      for a, b, c in zip(arr, arr[1:], arr[2:]):
        r.append(r[-1] + 1 if b - a == c - b else 2)
      return r

    left = runs(nums)
    right = runs(nums[::-1])[::-1]

    # Extending the longest existing run by 1, capped at n
    ans = min(n, max(left) + 1)

    # Try replacing each inner element nums[i]
    for i in range(1, n - 1):
      gap = nums[i + 1] - nums[i - 1]
      if gap % 2 != 0:
        continue

      d = gap // 2
      a = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
      b = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
      ans = max(ans, a + 1 + b)

    return ans