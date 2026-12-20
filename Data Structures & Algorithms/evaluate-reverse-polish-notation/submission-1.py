class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        op = {'+', '-', '*', '/'}

        for e in tokens:
            if e in op:
                a = stack.pop()
                b = stack.pop()

                if e == "+":
                    stack.append(a + b)
                
                elif e == '-':
                    stack.append(b - a)
                
                elif e == "*":
                    stack.append(a * b)
                
                else:
                    stack.append(int(b / a))
            
            else:
                stack.append(int(e))
        
        return stack[-1]