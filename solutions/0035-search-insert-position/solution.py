class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        if target in nums:
            return nums.index(target)    
        if target<min(nums):
            return 0    

        for i in range(len(nums)-1):
            if target>nums[i] and target<nums[i+1]:
                return i+1
        return len(nums)
            
        
        
