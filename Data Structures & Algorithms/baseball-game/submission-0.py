class Stack:
    def __init__(self):
        self.stack = []
    def isempty(self):
        return(self.stack == [])
    def Push(self,v):
        self.stack.append(v)
    def Pop(self):
        v = None
        if not self.isempty():
            v = self.stack.pop()
        return v
    def __str__(self):
        return(str(self.stack))

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        res = []
        S = Stack()
        for i in operations:
            if i == "+":
                S.Push(S.stack[-1] + S.stack[-2])
            elif i == "C":
                S.Pop()
            elif i == "D":
                S.Push(2 * S.stack[-1])
            else:
                S.Push(int(i))
        
        return sum(S.stack)

        