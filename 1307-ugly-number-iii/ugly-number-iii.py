import math


class Solution:

  def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    # Precompute pairwise and triple LCMs
    ab = math.lcm(a, b)
    bc = math.lcm(b, c)
    ac = math.lcm(a, c)
    abc = math.lcm(ab, c)

    def count_ugly(x: int) -> int:
      # Inclusion-Exclusion Principle
      return (
          (x // a)
          + (x // b)
          + (x // c)
          - (x // ab)
          - (x // bc)
          - (x // ac)
          + (x // abc)
      )

    # Binary search on the answer range [1, 2 * 10^9]
    low, high = 1, 2 * 10**9
    while low < high:
      mid = (low + high) // 2
      if count_ugly(mid) >= n:
        high = mid
      else:
        low = mid + 1

    return low