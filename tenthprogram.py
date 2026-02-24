#queue implementation using list
class queue:
    def __init__(self):
        self.items=[]
        #self.front=None
        #self.rear=None
    def is_empty(self):
        return len(self.items)==0
    def enqueue(self,data):
        self.items.append(data)
    def dequeue(self):
        if not self.is_empty():
             self.items.pop(0)
    def get_front(self):
        if not self.is_empty():
            return self.items[0]
    def get_rear(self):        
        if not self.is_empty():
            return self.items[-1]
    def size(self):
        return len(self.items)
q1=queue()
try: 
    print(q1.get_front())
except Exception as e:
    print(e)
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)
print("front item is:",q1.get_front())
print("rear item is:",q1.get_rear())

    
