class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # scratch pad for calucation
        stack = []

        for tok in tokens:

            if tok == '+':
                stack.append(stack.pop()+stack.pop())
            
            elif tok == '*':
                stack.append(stack.pop()*stack.pop())
            
            elif tok == '-':
                #stack = [9,4], we get 4-9 but we want 9-4
                a = stack.pop()
                b = stack.pop()
                stack.append(b-a)
            
            elif tok == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b/a))
            
            else:
                stack.append(int(tok))
        
        return int(stack.pop())


'''
o(n) for time complexity because n is number of elements in tokens
'''




        