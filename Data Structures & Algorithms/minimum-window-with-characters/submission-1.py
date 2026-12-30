class Solution:
    def minWindow(self, s: str, t: str) -> str:
        lens = len(s)
        lent = len(t)

        if lens < lent:
            return ""
        else:
            sleft = 0
            sright = 0
            dics = {}
            for j in t:
                if j not in dics:
                    dics[j] = 1
                else:
                    dics[j] += 1

            for k in range(lens):
                if s[k] in dics:
                    sleft = k
                    break

            for l in range(lens - 1, -1, -1):
                if s[l] in dics:
                    sright = l
                    break

            missing = lent
            ans = ""

            for m in range(sleft, sright + 1):
                if s[m] in dics:
                    if dics[s[m]] > 0:
                        missing -= 1
                    dics[s[m]] -= 1

                while missing == 0:
                    if ans == "" or (m - sleft + 1) < len(ans):
                        ans = s[sleft : m + 1]

                    if s[sleft] in dics:
                        dics[s[sleft]] += 1
                        if dics[s[sleft]] > 0:
                            missing += 1
                    sleft += 1

            return ans
