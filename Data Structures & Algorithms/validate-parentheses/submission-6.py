class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i == "[" or i =="{" or i =="(":
                stack.append(i)
            elif i == "]" and stack and stack[-1] == "[":
                stack.pop()
            elif i ==")" and stack and stack[-1] == "(":
                stack.pop()
            elif i =="}" and stack and  stack[-1] == "{":
                stack.pop()
            else:
                 stack.append(1)
            

        if len(stack) == 0:
            return True
        else:
            return False
        
        