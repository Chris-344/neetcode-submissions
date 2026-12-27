class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevIdx={}

        for i,n in enumerate(nums):
            diff=target-n
            if diff in prevIdx:
                return [prevIdx[diff],i]
            prevIdx[n]=i
        