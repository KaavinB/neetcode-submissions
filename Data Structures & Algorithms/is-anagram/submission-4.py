class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0] * 26

        if len(s) != len(t):
            return False
        
        for s_char, t_char in zip(s, t):
            count[ord(s_char) - ord('a')] += 1
            count[ord(t_char) - ord('a')] -= 1
        
        for letter in count:
            if letter != 0:
                return False
            
        return True