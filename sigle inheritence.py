#single inheritence
class parent:
    def add(self,a,b):
        print(a+b)
class child(parent):
    def mul(self,a,b):
        print(a*b)
p=child()
p.add(10,20)
p.mul(20,30)
