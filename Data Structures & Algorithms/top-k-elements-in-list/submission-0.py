class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f = {}
        for i in range(len(nums)):
            if nums[i] not in f:
                f[nums[i]] = 1
            else:
                f[nums[i]] += 1
        

        sorted_nums = sorted(f, key=f.get, reverse=True)
        return sorted_nums[:k] 