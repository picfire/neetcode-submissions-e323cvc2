class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        stack = list(digits)
        addon = 0 

        while stack and stack[-1] == 9:
            stack.pop()
            addon += 1 

        if stack:
            stack[-1] += 1
        else: 
            stack.append(1)

        return stack + [0] * addon
         