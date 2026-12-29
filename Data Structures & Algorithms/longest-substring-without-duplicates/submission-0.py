class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dic = {}          # how many of each letter are in the window
        startpos = 0      # left edge of the window
        count = 0         # best length so far

        for r in range(len(s)):
            ch = s[r]
            dic[ch] = dic.get(ch, 0) + 1

            while dic[ch] > 1:              # ch is repeated
                dic[s[startpos]] -= 1       # drop the leftmost letter
                startpos += 1

            count = max(count, r - startpos + 1)

        return count