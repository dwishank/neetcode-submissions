class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dict = {}
        left = 0
        ans = 0
        for i in range(len(s)):
            if s[i] not in dict:
                dict[s[i]] = 1
            else:
                dict[s[i]] += 1
            maxi = max(dict.values())
            if (i - left + 1) - maxi > k:
                dict[s[left]] -= 1
                left += 1
            
            ans = max(ans, i - left + 1)
            
        return ans
