class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        prevmap = {}
        # {key is number, value is index}

        for i,n in enumerate(nums):
            difference = target - n

            if difference in prevmap:
                return [prevmap[difference], i]

            else:
                prevmap[n] = i
        