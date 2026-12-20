class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res=[]
        nums.sort()
        i=0
        while i<len(nums):
            l,r=i+1,len(nums)-1
            while l<r:
                if (nums[i]+nums[l]+nums[r])==0:
                    res.append([nums[i],nums[l],nums[r]])
                    l,r=l+1,r-1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
                    # while l<r and nums[r]==nums[r+1]:
                    #     r-=1
                    continue
                if (nums[i]+nums[l]+nums[r]) < 0:
                    l+=1
                if (nums[i]+nums[l]+nums[r]) > 0:
                    r-=1

            j=i+1
            while j<len(nums) and nums[j]==nums[j-1]:
                j+=1

            i=j

        return res