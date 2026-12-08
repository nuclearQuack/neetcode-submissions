class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = list()
        
        for t in tokens:
            if t in {'+', '-', '*', '/'}:
                right = stack.pop()
                left = stack.pop()

                if t == '+':
                    result = left + right
                elif t == '-':
                    result = left - right
                elif t == '*':
                    result = left * right
                else:
                    result = int(left/right)
                
                stack.append(result)
            else:
                stack.append(int(t))
        return stack[0]