"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)

        previous_end = float("-inf")

        for current in intervals:
            if current.start < previous_end:
                return False

            previous_end = current.end

        return True
            
