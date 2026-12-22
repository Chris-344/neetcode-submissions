class Solution:
    def rob(self, nums: List[int]) -> int:
        maxAmt=[0]*len(nums)
        for i in range(len(nums)):
            if i==0:
                maxAmt[i]=nums[0]
                continue
            if i==1:
                maxAmt[i]=max(nums[0:2])
                continue
            maxAmt[i]=max(nums[i]+maxAmt[i-2],maxAmt[i-1])
        return maxAmt[-1]