class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        # create a stack
        # First in First out
        # fits here because we want to add operands in until we get the operator
        # then pop those values to use them

        stack = [] 

        for c in tokens:
            # print(stack)

            if c == '+':
                stack.append(int(stack.pop() + stack.pop()))
            elif c == '-':
                a,b = stack.pop(),stack.pop()                
                stack.append(b-a)
                
            elif c == '*':
                stack.append(int(stack.pop() * stack.pop()))
            elif c == '/':
                a,b = stack.pop(),stack.pop()                
                stack.append(int(float(b)/a))
            else:
                stack.append(int(c))
        
        return int(stack.pop())
        
        '''
        ["1","2","+","3","*","4","-"]
        ["1","2"]
        c = "+"

        stack.pop() = 1
        stack.pop() = 2
        stack = [3]

        c = "3"
        stack = [3,3]
        pop, pop, append val
        stack = [9]

        c = "4"
        stack = [9,4]

        c = "-"
        stack.append(9-4)
        stack = [5]

        return 5




        




        '''
        
        