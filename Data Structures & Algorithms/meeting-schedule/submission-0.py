"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x:x.start)
        for i in range(1,len(intervals)):
            prev,curr = intervals[i-1],intervals[i]
            if max(prev.start,curr.start) < min(prev.end,curr.end):
                return False
        return True