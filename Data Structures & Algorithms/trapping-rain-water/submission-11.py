class Solution:
    def trap(self, height: List[int]) -> int:
        maxL=0
        maxR=0
        
        l,r=0,len(height)-1
        res=0
        while l<r:
            maxL=max(maxL,height[l])
            maxR=max(maxR,height[r])

            if maxL<maxR:
                res+=max(min(maxL,maxR)-height[l],0)
                l+=1
            else:
                res+=max(min(maxL,maxR)-height[r],0)
                r-=1

        return res