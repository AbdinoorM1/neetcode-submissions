class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #make a set of the list of numbers
        #If the sets len is less than the len of the array, then it there are duplicates
        #If the sets len is equal to the len of the array, then there are no duplicates

        s = set(nums)
        return len(s) < len(nums) #returns true if there are duplicates, and false if not
        