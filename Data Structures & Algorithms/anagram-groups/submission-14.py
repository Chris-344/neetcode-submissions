class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res=defaultdict(list)

        for s in strs:
            freq={}
            for ch in s:
                freq[ch] = 1 + freq.get(ch,0)
            res[tuple(sorted(freq.items()))].append(s)

        return list(res.values())