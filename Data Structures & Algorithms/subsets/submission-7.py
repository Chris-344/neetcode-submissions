class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        arr=[]
        res=[]

        def subs(i):
            if i==len(nums):
                res.append(arr.copy())
                return

            arr.append(nums[i])
            subs(i+1)
            
            arr.pop()
            subs(i+1)
        
        subs(0)
        return res