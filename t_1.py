class person:
    def __init__(self,name):
        self.name = name

    def greet(self):
        print(f"Greeting my friend {self.name}")


p1 = person("Rohit")
p2 = person("Rahul")


p1.greet()
p2.greet()
