class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')': '(', ']': '[', '}':'{'}
        stack = deque()

        for a in s:
            if a in brackets.values():
                stack.append(a)
            elif len(stack)>0 and stack[-1] == brackets.get(a):
                stack.pop()
            else:
                print ("a")
                return False
        return len(stack)==0