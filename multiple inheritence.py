#multiple inheritence
class first:
    def add(self):
        print("first class")
class second:
    def mul(self):
        print("second class")
class third(first, second):
    def sub(self):
        print("third class")
p=third()
p.add()
p.mul()
p.sub()
