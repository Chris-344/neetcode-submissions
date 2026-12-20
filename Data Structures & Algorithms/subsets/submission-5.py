class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        arr=[]
        res=[]

        def subs(arr,i):
            if i==len(nums):
                res.append(arr.copy())
                return

            arr.append(nums[i])
            subs(arr,i+1)
            
            arr.pop()
            subs(arr,i+1)
        
        subs(arr,0)
        return res