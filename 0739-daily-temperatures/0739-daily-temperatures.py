class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        monoStack = deque()
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while monoStack and monoStack[-1][0] < temperatures[i]:
                temp = monoStack.pop()
                res[temp[1]] = i-temp[1]
            monoStack.append((temperatures[i], i))
        
        return res