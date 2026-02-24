class employee:
    def __init__(self,empid=None,salary=None,name=None):
        self.empid=empid
        self.salary=salary
        self.name=name
    def setempid(self,empid):
        self.empid=empid
    def setsalary(self,salary):
            self.salary=salary
    def setname(self,name):
            self.name=name
    def getempid(self):
            return self.empid
    def getsalary(self):
           return self.salary
    def getname(self):
          return self.name
1=employee()
e2=employee(1,40000,"rounak")
e1.setempid(2)
e1.setsalary(50000)
e1.setname("ritesh")
print(e1.getempid(),e1.getsalary(),e1.getname())  
print(e2.getempid(),e2.getsalary(),e2.getname())  
e