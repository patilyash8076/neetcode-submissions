class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_s = sorted((val, i) for i, val in enumerate(nums))
        left = 0
        right = len(nums_s) - 1

        while left < right:
            total = nums_s[left][0] + nums_s[right][0]
            if total == target:
                return sorted([nums_s[left][1], nums_s[right][1]])
            elif total > target:
                right -= 1
            elif total < target:
                left += 1
