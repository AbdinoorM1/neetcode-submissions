class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set(nums)
        return len(s) < len(nums)
        #if the len is the same, then no duplicates (return True)

        