class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = 0
        max2 = 0
        
        for num in nums:
            abs_val = abs(num)
            if abs_val > max1:
                max2 = max1
                max1 = abs_val
            elif abs_val > max2:
                max2 = abs_val
                
        return max1 * max2 * 100000
