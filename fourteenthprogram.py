class node:
    def __init__(self,item=None,prev=None,next=None):
        self.data=item
        self.prev=prev
        self.next=next
class deque:
    def __init__(self):
        self.front=None
        self.rear=None
        self.item_count=0
    def is_empty(self):
        return self.item_count==0
    def insert_front(self,item):
        n=node(item,None,self.front)
        if self.is_empty():
            self.rear=n
        else:
            self.front.prev=n
        self.front=n
        self.item_count+=1
    def insert_rear(self,item):
        n=node(item,self.rear,None)
        if self.is_empty():
            self.front=n
        else:
            self.rear.next=n
        self.rear=n
        self.item_count+=1
    def delete_front(self):
        if self.is_empty():
            print("Deque is empty")
        if self.front==self.rear:
            self.front=None
            self.rear=None
        else:
            self.front=self.front.next
            self.front.prev=None
        self.item_count-=1
    def delete_rear(self):
        if self.is_empty():
            print("Deque is empty")
        if self.front==self.rear:
            self.front=None
            self.rear=None
        else:
            self.rear=self.rear.prev
            self.rear.next=None
        self.item_count-=1
    def get_front(self):
        if self.is_empty():
            print("Deque is empty")
        return self.front.data
    def get_rear(self):      
        if self.is_empty():
            print("Deque is empty")
        return self.rear.data
    def size(self):
        return self.item_count
d=deque()
d.insert_front(10)
d.insert_front(20)
d.insert_rear(30)
print(d.get_front(),d.get_rear())
