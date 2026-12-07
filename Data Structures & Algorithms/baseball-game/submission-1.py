class Solution:
    def calPoints(self, operations: List[str]) -> int:
        res=0
        stack=[]
        for i in operations:
            if i=="C":
                stack.pop()
            elif i=="D":
                temp=stack[-1]
                stack.append(2*int(temp))
            elif i=="+":
                t1=stack.pop()
                t2=stack[-1]
                stack.append(t1)
                stack.append(int(t1)+int(t2))
            
            else:
                stack.append(int(i))
        return sum(stack)
