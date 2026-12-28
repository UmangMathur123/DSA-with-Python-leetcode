class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        is_lit = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                is_lit[i] = True
                
        added_bulbs = 0
        i = 0
        while i < n:
            if not is_lit[i]:
                added_bulbs += 1
                i += 3
            else:
                i += 1
                
        return added_bulbs
