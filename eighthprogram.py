from secondprogram import *
class stack:
    def __init__(self):
        self.sll=SLL()
        self.item_count=0
    def is_empty(self):
        return self.sll.is_empty()
    def push(self,data):
        self.sll.insert_at_start(data)
        self.item_count+=1
    def pop(self):
        if not self.is_empty():
            data=self.sll.start.item
            self.item_count-=1
    def peek(self):
        if not self.is_empty():
            return self.sll.start.item
    def size(self):
        return self.item_count
s1=stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("top item is:",s1.peek())
print("size of the stack is:",s1.size())
s1.pop()
print("top item is :",s1.peek())
    
    