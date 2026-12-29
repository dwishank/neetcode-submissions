class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # 1. s1 must fit inside s2
        if len(s1) > len(s2):
            return False

        # 2. Count s1 using your exact logic
        dict_s1 = {}
        for i in range(len(s1)):
            if s1[i] not in dict_s1:
                dict_s1[s1[i]] = 1
            else:
                dict_s1[s1[i]] += 1

        # 3. Check each window of size len(s1) inside s2
        window_size = len(s1)
        for i in range(len(s2) - window_size + 1):
            sub = s2[i : i + window_size]
            
            dict_sub = {}
            for j in range(len(sub)):
                if sub[j] not in dict_sub:
                    dict_sub[sub[j]] = 1
                else:
                    dict_sub[sub[j]] += 1
                    
            if dict_s1 == dict_sub:
                return True

        return False
