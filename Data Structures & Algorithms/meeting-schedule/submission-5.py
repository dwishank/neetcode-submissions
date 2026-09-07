class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        start1 = 0
        end1 = 0
        intervals.sort(key=lambda x: x.start)
        for i in intervals:

            if((start1 == 0)) and (end1 == 0):
                start1 = i.start
                end1 = i.end

            else:
                if(i.start >= end1):
                    start1 = i.start
                    end1 = i.end
                else:
                    return(False)
        return(True)