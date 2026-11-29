class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s, dict_t = defaultdict(int), defaultdict(int)

        if len(s) != len(t):
            return False

        for s_char, t_char in zip(s, t):
            dict_s[s_char] += 1
            dict_t[t_char] += 1
        
        return dict_s == dict_t
