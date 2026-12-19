class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d, l, res, maxf = {}, 0, 0, 0

        for r in range(len(s)):
            if s[r] not in d:
                d[s[r]] = 0
            d[s[r]] += 1
            maxf = max(maxf, d[s[r]])
            
            while (r - l + 1) - maxf > k:
                d[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)
        
        return res