class Solution:
    def canPartition(self, nums):
        total = sum(nums)

        if total % 2 != 0:
            return False

        target = total // 2

        dp = [False] * (target + 1)

        dp[0] = True

        for x in nums:

            for s in range(target, x - 1, -1):

                dp[s] = dp[s] or dp[s - x]

            if dp[target]:
                return True

        return dp[target]