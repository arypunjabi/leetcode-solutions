class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq = {}
        runningSize = 0

        L = 0
        
        for R in range(len(s)):
            freq[s[R]] = freq.get(s[R], 0) + 1
            while freq[s[R]] > 1:
                freq[s[L]] -= 1
                L += 1
            runningSize = max(runningSize, R-L+1)
        
        return runningSize
