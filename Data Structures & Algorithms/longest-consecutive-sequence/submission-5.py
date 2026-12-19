class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        numSet=set(nums)

        obj={}
        maxLen=0
        for n in numSet:
            if n-1 not in numSet:
                obj[n]=1
                i=1
                while n+i in numSet:
                    i+=1
                maxLen=max(maxLen,i)
        return maxLen