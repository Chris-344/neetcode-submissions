class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictA=defaultdict(int)
        dictB=defaultdict(int)

        for c in s:
            dictA[c]+=1

        for ch in t:
            dictB[ch]+=1

        return dictA==dictB