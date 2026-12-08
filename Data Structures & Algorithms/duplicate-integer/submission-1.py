class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        real_value = list(set(nums))
        if len(real_value) == len(nums):
            return False
        else:
            return True
        