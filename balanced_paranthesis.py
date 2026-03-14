class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        closed_dict = {'}' : '{',  ']' : '[', ')' : '('}
        for v in s:
            if v in closed_dict:
                if stack and stack[-1] == closed_dict[v]:
                    stack.pop()
                else: 
                    return False
            else:
                stack.append(v)
        return len(stack) == 0
    
if __name__ == "__main__":
    obj = Solution()  
    s = "()[]{}"
    result = obj.isValid(s)  
    print(result)  # Output: True