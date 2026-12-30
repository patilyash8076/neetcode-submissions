from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd = Counter(s)
        td = Counter(t)
        if len(s) != len(t):
            return False
        for key in sd.keys():
            if sd[key] != td[key]:
                return False
        return True

        