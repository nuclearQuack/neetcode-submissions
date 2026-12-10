from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dict = defaultdict(int)
        t_dict = defaultdict(int)

        for element in s:
            s_dict[element] += 1
        for element in t:
            t_dict[element] += 1

        return s_dict == t_dict