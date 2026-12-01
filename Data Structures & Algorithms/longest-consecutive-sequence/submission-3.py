class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        maxc = 1
        c = 1
        for i in range(len(nums)-1):
            if nums[i] + 1 == nums[i+1]:
                c = c+1
                maxc = max(maxc , c)
            elif nums[i] != nums[i+1]:
                c =1 
        return maxc

        