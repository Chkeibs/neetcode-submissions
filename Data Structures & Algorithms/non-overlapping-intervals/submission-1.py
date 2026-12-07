class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort()

        removals = 0
        previous_end = float("-inf")

        for start, end in intervals:

            if start < previous_end:
                removals += 1

                previous_end = min(previous_end, end)

            else:
                previous_end = end

        return removals