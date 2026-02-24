#doubly linked list code
class node:
    def __init__(self,prev=None,item=None,next=None):
        self.item=item
        self.prev=prev
        self.next=next
class DLL:
    def __init__(self,start=None):
        self.start=start
    def is_empty(self):
        return self.start==None
    def insert_at_start(self,data):
        n=node(None,data,self.start)
        if not self.is_empty():
            self.start.prev=n
            self.start=n
    def insert_at_last(self,data):
        temp=self.start 
        if self.start!=None:
            while temp.next!=None:
                temp=temp.next  
        n=node(temp,data,None)
        if temp==None:
            self.start=n
        else:temp.next=n
    def search(self,data):
        temp=self.start
        while temp!=None:
            if temp.item==data:
                return temp
            temp=temp.next
        return None
    def insert_after(self,temp,data):
        if temp!=None:
            n=node(temp,data,temp.next)
            if temp.next!=None:
                temp.next.prev=n
            temp.next=n
    def print_list(self):
        temp=self.start
        while temp!=None:
            print(temp.item,end=' ')
            temp=temp.next
    def __iter__(self):
        return SLLIIterator(self.start)
    
class SLLIIterator:
    def __init__(self,start):
        self.current=start
    def __iter__(self):
        return self 
    def __next__(self):
        if not self.current:
            raise StopIteration  
        data=self.current.item
        self.current=self.current.next
        return data
    
    def delete_first(self):
        if self.start!=None:
            self.start=self.start.next
            if self.start!=None:
                self.start.prev=None
    def delete_last(self):
        if self.start==None:
            pass 
        elif self.start.next==None:
            self.start=None
        else:
            temp=self.start
            while temp.next!=None:
                temp=temp.next
            temp.prev.next=None




    
    
    