class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res=[]        
        candidates.sort()

        def dfs(curr,total,i):
            if total==target:
                res.append(curr.copy())
                return
            if total>target or i>=len(candidates):
                return
            
            curr.append(candidates[i])
            dfs(curr,total+candidates[i],i+1)

            curr.pop()

            j=i+1
            while j<len(candidates) and candidates[j]==candidates[j-1]:
                j+=1

            dfs(curr,total,j)

        dfs([],0,0)
        return res