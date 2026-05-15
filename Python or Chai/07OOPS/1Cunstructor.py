class Person:
    def __init__(self, n, o):
        print('Hey i am a person')
        self.name = n 
        self.occ = o
        

    def info(self, rollNO):
        print(f"{self.name} is a {self.occ} and roll: {rollNO}")


a = Person('prince', 'Developer')
a.info(rollNO=317)
b = Person('Sagar', 'HR')
# a.name = 'Sagar'
# a.occ = 'HRI'
b.info(rollNO=331)