class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[0]*len(nums)

        pre=1
        for i in range(len(nums)):
            res[i]=pre
            pre=pre*nums[i]

        post=1
        for j in range(len(nums)-1,-1,-1):
            res[j]=post*res[j]
            post=post*nums[j]
        return res