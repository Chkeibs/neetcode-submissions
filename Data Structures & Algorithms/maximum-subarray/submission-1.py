class Solution:
    def maxSubArray(self, nums):
        #Greedy
        current = nums[0]
        best = nums[0]

        for i in range(1, len(nums)):
            x = nums[i]

            current = max(x, current + x)

            best = max(best, current)

        return best