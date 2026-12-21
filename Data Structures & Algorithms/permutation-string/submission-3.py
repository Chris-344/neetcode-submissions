class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
            
        cmpDict = defaultdict(int)
        obj2 = defaultdict(int)

        for i in range(len(s1)):
            cmpDict[s1[i]] += 1
            obj2[s2[i]] += 1

        l = 0
        for r in range(len(s1), len(s2)):
            if obj2 == cmpDict:
                return True

            obj2[s2[l]] -= 1
            if obj2[s2[l]] == 0:
                del obj2[s2[l]]
            obj2[s2[r]] += 1
            l += 1

        return obj2 == cmpDict