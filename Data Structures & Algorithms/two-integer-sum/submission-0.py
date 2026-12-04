class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        library = dict()

        for i, n in enumerate(nums):
            if target - n not in library:
                library[n] = i
            else:
                return [library[target-n], i]
        