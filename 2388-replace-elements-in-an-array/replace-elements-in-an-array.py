class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            
            del pos[old_val]
            pos[new_val] = idx
            
        return nums
