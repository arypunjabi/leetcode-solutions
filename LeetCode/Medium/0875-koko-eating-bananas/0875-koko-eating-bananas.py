class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minVal = 1
        maxVal = 0


        def simulate(rate):
            simHrs = 0
            for pile in piles:
                hrs = math.ceil(pile/rate)
                simHrs += hrs
            return simHrs

        for numB in piles:
            maxVal = max(numB, maxVal)

        res = maxVal

        while minVal <= maxVal:
            mid = (minVal + maxVal) // 2
            simHrs = simulate(mid)

            if simHrs > h:
                minVal = mid + 1
            else:
                maxVal = mid - 1
                res = mid
        return res