'''class animal:
    def __init__(self):
        print("this is simple class")
p1=animal()
class simple:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(name)
        print(age)
p1=simple('chenna','age')
class simple:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print("my name is",name,"my age is",age)
p=simple('chenna',21)
print(p.name)
print(p.age)'''
#inheritence concpet
class animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def fun():
        print("animal name is",name,'age is',age)
class dog(animal):
    def sound(self):
        print("dog sounds like bow bow")
p=dog()
p.fun('puppy',12)
p.sound()


