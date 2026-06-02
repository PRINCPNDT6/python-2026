class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def showDetails(self):
        print(f"The name of Employee: {self.id} is {self.name}")


class Proggramer(Employee):
    def showLanguage(self):
        print("The default language is python:")

e = Employee("Rohan", 420)
e.showDetails()

p = Proggramer('prince', 317)
p.showLanguage()
p.showDetails()

 