#methodoverriding
class animal:
    def speak(self):
        print("animal makes sound")
class dog(animal):
    def speak(self):
        print("dog barks")
class cat(animal):
    def speak(self):
        print("cat mewos")
p=cat()
p.speak()
