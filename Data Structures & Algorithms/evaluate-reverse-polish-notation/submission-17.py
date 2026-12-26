class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ['+', '-', '*', '/']

        for a in tokens:
            if a in operators:
                # stack operations
                b = int(stack.pop())
                c = int(stack.pop())
                if a == '+':
                    stack.append(b+c)
                elif a == '-':
                    stack.append(c-b)
                elif a == '*':
                    stack.append(c*b)
                elif a == '/':
                    stack.append(c/b)
            else:   
                stack.append(a)
        return int(stack.pop())