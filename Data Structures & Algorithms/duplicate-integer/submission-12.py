class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_set = set()

        for number in nums:
            if number in new_set:
                return True
            new_set.add(number)
        return False