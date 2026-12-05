class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        T = nums[0]
        V = nums[0]
        Tmin = min(T,0)

        for i in range (1,len(nums)):
            T+=nums[i]
            if T - Tmin>V:
                V = T- Tmin
            elif T<Tmin:
                Tmin=T
        return V