from collections import deque

class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.items:
            return self.items.pop()
        else:
            print("pop() error: Stack is empty.")
            return None

    def peek(self):
        if self.items:
            return self.items[-1]
        else:
            print("peek() error: Stack is empty.")
            return None

    def size(self):
        return len(self.items)


def postfixEval(expr):
    stack = Stack()
    
    for x in expr:
        if x in ["+", "-", "*", "/"]:
            a = stack.pop()
            b = stack.pop()

            if x == "+":
                c = a + b

            if x == "-":
                c = b - a

            if x == "*":
                c = a * b

            if x == "/":
                c = b/a

            stack.push(c)

        else:
            stack.push(float(x))
    
    return stack.pop()

def validParentheses(s):
    if s is None:
        return True

    stack = Stack()

    for x in s:
        if x in "({[":
            stack.push(x)

        if x in ")]}":
            if stack.isEmpty():
                return False

            y = stack.pop()

            if (x == ")" and y != "(") or (x == "}" and y != "{") or (x == "]" and y != "["):
                return False    
    
    return stack.isEmpty()

def reverseString(s):
    stack = Stack()

    if s is None:
        return

    for c in s:
        stack.push(c)

    string = ""

    while stack.isEmpty() is not True:
        c = str(stack.pop())
        string = string + c
        
    return string
          
class MovingAverage:
    
    def __init__(self, size):
        self.size = size
        self.window = deque()
        self.sum = 0   
        
        pass
        
    def next(self, val):
        self.window.append(val)
        self.sum = self.sum + val

        if len(self.window) > self.size:
            val = self.window.popleft()
            self.sum = self.sum - val

        return self.sum/len(self.window)






