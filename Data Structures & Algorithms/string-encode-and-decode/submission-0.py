from typing import List

class Solution:
    def encode(self, strs: List[str]) -> str:
        s1 = ""
        for i in strs:
            s1 += str(len(i)) + "#" + i
        return s1

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        
        while i < len(s):
            # 1. Find the delimiter '#' starting from index i
            j = i
            while s[j] != "#":
                j += 1
            
            # 2. Extract the length (everything between i and j)
            length = int(s[i:j])
            
            # 3. Extract the word right after '#' and add to result
            word_start = j + 1
            word_end = word_start + length
            res.append(s[word_start:word_end])
            
            # 4. Jump i to the start of the next encoded word
            i = word_end
            
        return res
