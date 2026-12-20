class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res=set()
        nums.sort()
        for i in range(len(nums)-1):
            l,r=i+1,len(nums)-1
            while l<r:
                if (nums[i]+nums[l]+nums[r])==0:
                    res.add((nums[i],nums[l],nums[r]))
                    l,r=l+1,r-1
                    continue
                if (nums[i]+nums[l]+nums[r]) < 0:
                    l+=1
                if (nums[i]+nums[l]+nums[r]) > 0:
                    r-=1
                

        return list(res)