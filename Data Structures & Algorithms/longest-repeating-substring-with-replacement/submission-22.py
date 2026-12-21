class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        res=0
        freq=defaultdict(int)
        maxF=0
        for r in range(len(s)):
            
            freq[s[r]]+=1
            
            maxF=max(maxF,freq[s[r]])
            while (r-l+1)- maxF > k:
                freq[s[l]]-=1
                l+=1
                
            res=max(r-l+1,res)

        return res