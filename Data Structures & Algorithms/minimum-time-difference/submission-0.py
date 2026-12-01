class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        minutes = []
        for t in timePoints:
            hours = int(t[0:2])
            mi = int(t[3:])
            m = hours * 60 + mi
            if m in minutes:
                return 0
            minutes.append(m)
        minutes.sort()

        res = float('inf')
        for i in range(len(minutes)-1):
            res = min(res, minutes[i+1]-minutes[i])
        res = min(res, (1440-minutes[-1])+minutes[0])
        return res