# Implementation of stack using linked list
class node:
    def __init__(self,item=None,next=None):
        self.item=item
        self.next=next
class stack:
    def __init__(self):
        self.start=None
        self.item_count=0
    def is_empty(self):
        return self.start==None
    def push(self,data):
        n=node(data,self.start)
        self.start=n
        self.item_count+=1
    def pop(self):
        if not self.is_empty():
            data=self.start.item
            self.start=self.start.next
            self.item_count-=1
            return data
        else:
            return "stack is empty"
    def peek(self):
        if not self.is_empty():
            return self.start.item
        else:
            return "stack is empty"
    def size(self):
        return self.item_count
s1=stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("total elements in stack:",s1.size())
print("top element is:",s1.peek())
print("popped element is:",s1.pop())
print("total elements in stack after pop:",s1.size())
print("top element after pop is:",s1.peek())
