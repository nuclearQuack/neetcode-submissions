from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = defaultdict(int)

        for element in nums:
            hash[element] += 1

        for value in hash.values():
            if value > 1:
                return True

        return False