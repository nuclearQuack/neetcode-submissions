class Solution:
    def isValid(self, s: str) -> bool:
        stack = list()
        for c in s:
            if   c == '(' or c == '{' or c == '[':
                stack.append(c)
            elif c == ')' and len(stack) > 0 and stack[len(stack)-1] == '(': 
                stack.pop()
            elif c == '}' and len(stack) > 0 and stack[len(stack)-1] == '{': 
                stack.pop()
            elif c == ']' and len(stack) > 0 and stack[len(stack)-1] == '[': 
                stack.pop()
            else:
                return False
        return stack == []
