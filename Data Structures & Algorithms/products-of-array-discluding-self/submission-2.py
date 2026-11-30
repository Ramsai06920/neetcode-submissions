class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out = [1]*n
        #prefix
        prefix = 1
        for i in range(n):
            out[i] = prefix
            prefix = prefix*nums[i]

        sufix = 1
        for i in range(n-1, -1, -1):
            out[i] *= sufix
            sufix *=nums[i]
        
        return out
