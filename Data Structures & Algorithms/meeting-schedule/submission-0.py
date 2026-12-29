"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        visited = {}
        for interval in intervals:
            for i in range(interval.start, interval.end):
                if i in visited:
                    return False
                else:
                    visited[i] = 1
        return True

                


