class Person:
    name = 'Prince'
    occupation = 'Software Developer'
    netWorth = 10
    def info(self):
        print(f"{self.name} is a {self.occupation}")

a = Person()
a.name = 'Prince Sharma'
print(a.name)

b = Person()
b.name = 'Sagar'

a.info()
b.info()