class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')': '(', ']': '[', '}':'{'}
        stack = []

        for a in s:
            if a in brackets.values():
                stack.append(a)
            elif stack and stack[-1] == brackets.get(a):
                stack.pop()
            else:
                print ("a")
                return False
        return len(stack)==0