from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cnt1 = Counter(s)
        cnt2 = Counter(t)

        if len(cnt1) != len(cnt2):
            return False
        
        for c, _ in cnt1.items():
            if cnt1[c]!=cnt2[c]:
                return False
        return True

        