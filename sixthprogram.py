class stack(list):
    def is_empty(self):
        return len(self)==0
    def push(self,data):
        self.append(data)
    def pop(self):
        if not self.is_empty():
            return super().pop()
        else:
            return("stack is empty")
    def peek(self):
        if not self.is_empty():
            return self[-1]
        else:
            return("stack is empty")
    def size(self):
        return len(self)
    def insert(self,index,data):
        return super().insert(index,data)
s1=stack()
s1.insert(0,10)
s1.push(10)
s1.push(20)
s1.push(30)
print("top value is:",s1.peek())
print("the removed element is:",s1.pop())


        