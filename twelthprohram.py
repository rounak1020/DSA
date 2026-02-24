class deque:
    def __init__(self):
        self.item=[]
    def is_empty(self):
        return len(self.item)==0
    def insert_front(self, item):
        self.item.insert(0, item)
    def insert_rear(self, item):
        self.item.append(item)
    def delete_front(self):
        if self.is_empty():
            raise Exception("Deque is empty")
        return self.item.pop(0)
    def delete_rear(self):
        if self.is_empty():
            raise Exception("Deque is empty")
        return self.item.pop()
    def get_front(self):
        if self.is_empty():
            raise Exception("Deque is empty")
        return self.item[0]
    def get_rear(self):
        if self.is_empty():
            raise Exception("Deque is empty")
        return self.item[-1]
    def size(self):
        return len(self.item)
d1=deque()
d1.insert_front(10)
d1.insert_front(20)
d1.insert_rear(30)
print("Front item:", d1.get_front())