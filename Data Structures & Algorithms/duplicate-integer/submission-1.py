class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        r = {}
        for i in nums:
            if i not in r:
                r[i] = 1
            else:
                return True
        return False
        