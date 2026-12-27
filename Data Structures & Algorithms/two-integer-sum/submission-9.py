class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict() #stores the number and its index 

        for i in range(len(nums)): 
            diff = target - nums[i] 
            if diff in d:
                answer = [d[diff]] 
                answer.append(i)
                return answer
            else:
                d[nums[i]] = i 

            