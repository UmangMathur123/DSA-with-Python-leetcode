class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        stack = []

        # 1. Add contribution of each element as the MAXIMUM
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] <= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i
                total += (mid - left) * (right - mid) * nums[mid]
            stack.append(i)

        stack.clear()

        # 2. Subtract contribution of each element as the MINIMUM
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i
                total -= (mid - left) * (right - mid) * nums[mid]
            stack.append(i)

        return total
