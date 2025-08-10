#multilevel inheritence
class grandpa:
    def house(self):
        print("own house")
class father(grandpa):
    def car(self):
        print("own car")
class son(father):
    def bike(self):
        print("own bike")
p=son()
p.house()
p.car()
p.bike()
