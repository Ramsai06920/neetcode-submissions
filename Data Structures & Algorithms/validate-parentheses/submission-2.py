class Solution:
    def isValid(self, s: str) -> bool:
        if not s: 
            return True 
        stack = []

        for i in range(len(s)):
            if s[i]=='[' or s[i] == '(' or s[i]=='{':
                stack.append(s[i])
            else :
                if not stack:
                     return False 
                elif s[i] == ']' and stack[-1] == '[':
                    stack.pop()
                elif s[i] == '}' and stack[-1] == '{':
                    stack.pop()
                elif s[i] == ')' and stack[-1] == '(':
                    stack.pop()
                else :
                    return False

        return len(stack)==0