class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        out = []
        for t in range(len(nums)-2):
            if t > 0 and nums[t] ==  nums[t-1]:
                continue
            left = t+1
            right = len(nums) -1
            while left < right :
                if (nums[left] + nums[right] > -nums[t]):
                    right -=1
                elif (nums[left] + nums[right] < -nums[t]):
                    left +=1
                elif (nums[left] + nums[right] == -nums[t]):
                    out.append([nums[left],nums[right], nums[t]])
                    left += 1
                    right -= 1
                    while left< right and nums[left] ==  nums[left-1]:
                        left +=1

        return out
            