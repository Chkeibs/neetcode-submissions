class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda x: x[1])

        previous_end = float("-inf")
        kept = 0

        for start, end in intervals:

            if start >= previous_end:
                kept += 1
                previous_end = end

        return len(intervals) - kept