class Solution:
    def canJump(self, nums):
        #Forward Greedy
        farthest = 0

        for i, x in enumerate(nums):

            if i > farthest:
                return False

            farthest = max(farthest, i + x)

            if farthest >= len(nums) - 1:
                return True

        return True