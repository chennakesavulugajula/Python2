#multipath inheritence
class parent:
    def money(self):
        print("money is distributed")
class child1(parent):
    def ed1(self):
        print("b.tech")
class child2(parent):
    def ed2(self):
        print("degree")
c1=child1()
c2=child2()
c1.money()
c2.money()
c1.ed1()
c2.ed2()
