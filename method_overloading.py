#method overloading
class simple:
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)
a=simple()
a.add(10,20,2)
