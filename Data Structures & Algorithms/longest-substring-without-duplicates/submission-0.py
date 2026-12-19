class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res, l, window = 0, 0, set()

        for r, c in enumerate(s):
            if c not in window:
                window.add(c)
                res = max(res, len(window))
            else:
                while c in window:
                    window.remove(s[l])
                    l += 1
                window.add(c)

        return res