class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        flag=0
        for i in range(0,len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    flag +=1
                    break
        
            if flag>0:
                return i,j 