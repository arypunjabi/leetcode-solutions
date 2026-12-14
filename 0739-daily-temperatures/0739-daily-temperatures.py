class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        monoStack = deque()
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while monoStack and temperatures[monoStack[-1]] < temperatures[i]:
                temp = monoStack.pop()
                res[temp] = i-temp
            monoStack.append(i)
        
        return res