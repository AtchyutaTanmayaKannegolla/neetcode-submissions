class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        r={}
        for i in nums:
            if i not in r:
                r[i]=1
            else:
                r[i]+=1
        for keys,values in r.items():
            if values>1:
                return True
        else:
                return False
        