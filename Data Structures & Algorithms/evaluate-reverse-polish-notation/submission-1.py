class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in range(len(tokens)):
            if tokens[i] not in '+-*/':
                stack.append(int(tokens[i]))
            else:
                if not stack:
                    return 0
                elif tokens[i] == '+':
                    s = stack.pop(-2) + stack.pop(-1)
                    stack.append(s)
                elif tokens[i] == '-':
                    s = stack.pop(-2) - stack.pop(-1)
                    stack.append(s)
                elif tokens[i] == '*':
                    s = stack.pop(-2) * stack.pop(-1)
                    stack.append(s)
                elif tokens[i] == '/':
                    s = int(stack.pop(-2) / stack.pop(-1))
                    stack.append(s)

        return stack[-1]
        