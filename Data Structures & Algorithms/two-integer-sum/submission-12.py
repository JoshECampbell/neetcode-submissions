class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hold = {}

        for i, num in enumerate(nums): 
            diff = target - num 

            if diff in hold: 
                return [hold[diff], i]
            else: 
                hold[num] = i
        
        
