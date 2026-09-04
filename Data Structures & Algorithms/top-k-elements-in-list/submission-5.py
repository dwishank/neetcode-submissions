class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        b = {}
        c = []
        for i in nums:
            if i not in b:
                b[i] = 1
            else:
                b[i] += 1
        for j in sorted(b, key=lambda x: b[x], reverse=True)[:k]:
            c.append(j)
        return c