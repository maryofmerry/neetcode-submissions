from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
                    
            listS = []
            listT = []
            for i in range(len(s)):
                listS.append(s[i])
                listT.append(t[i])

            newS = Counter(listS)
            newT = Counter(listT)
            return newS == newT