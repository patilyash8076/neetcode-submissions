from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # solution 1
        # counts = Counter(nums)
        # for value in counts.values():
        #     if value > 1:
        #         return True
        # return False
        # solution 2
        if len(set(nums)) != len(nums):
            return True
        return False