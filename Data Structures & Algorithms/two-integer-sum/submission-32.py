class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        new_set = set()

        for i,number in enumerate(nums):
            difference = target - number

            if difference in new_set:
                return [nums.index(difference),i]
            new_set.add(number)