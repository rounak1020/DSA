#stack implementation using list
class stack:
    def __init__(self):
        self.item=[]
    def is_empty(self):
        return len(self.item)==0
    def push(self,data):
        self.item.append(data)
    def pop(self):
        if not self.is_empty():
            return self.item.pop()
        else:
            return ("stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.item[-1]
        else:
            return("stack is empty")
    def size(self):
        return len(self.item)
s1=stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("the top element is:",s1.peek())
print("the removed element is:",s1.pop())
print("top element:",s1.peek())