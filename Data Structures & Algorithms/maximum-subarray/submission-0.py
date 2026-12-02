class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cs = nums[0]
        ms = nums[0]

        for n in nums[1:]:
            cs = max(n, cs+n)
            ms = max(ms, cs)
        return ms
        