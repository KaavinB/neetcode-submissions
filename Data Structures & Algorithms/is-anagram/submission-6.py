from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        s_dict = defaultdict(int)
        t_dict = defaultdict(int)

        for s_char, t_char in zip(s, t):
            s_dict[s_char] += 1
            t_dict[t_char] += 1
        
        return s_dict == t_dict