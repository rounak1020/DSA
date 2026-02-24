from secondprogram import* 
class stack(SLL):
    def __init__(self):
        super().__init__()
        self.item_count=0
    def is_empty(self):
        return super().is_empty()
    def push(self,data):
        self.insert_at_start(data)
        self.item_count+=1
    def pop(self):
        if not self.is_empty():
            data=self.start.item
            self.delete_at_start()
            self.item_count-=1
         
    def peek(self):
        if not self.is_empty():
            return self.start.item
    def size(self):
        return self.item_count
s1=stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("top element is:",s1.peek())



    
        
    
