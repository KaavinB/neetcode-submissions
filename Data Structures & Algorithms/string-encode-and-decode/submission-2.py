class Solution:

    def encode(self, strs: List[str]) -> str:
        answer = ""

        for string in strs:
            answer += str(len(string)) + "#" + string
        
        return answer

    def decode(self, s: str) -> List[str]:
        answer = []
        i = 0

        while i < len(s):
            j = i
            
            while s[j] != '#':
                j += 1
            
            length = int(s[i:j])
            answer.append(s[j+1:j+length+1])
            i = j + length + 1
        
        return answer
