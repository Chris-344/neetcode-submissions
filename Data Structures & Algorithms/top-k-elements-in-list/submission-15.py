class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        freq=Counter(nums)
        arr=defaultdict(list)

        for key,item in freq.items():
            arr[item].append(key)

        res=[] 

        for i in range(len(nums),-1,-1):
            for ar in arr[i]:
                res.append(ar)
                if len(res)==k:
                    return res
        return res