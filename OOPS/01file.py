class Student:
    def __init__(self, name, roll, course, team):
        self.name = name
        self.roll = roll
        self.course = course
        self.team = team
    
    def studentDetails(self):
        return print(f'{self.name} completed {self.course} with team {self.team}')
    
team1 = 'A'
team2 = 'B'


StudentOne = Student('Prince Sharma', 317, 'BCA', team1)
StudentTwo = Student('Riya Dubey', 331, 'BCA', team2)

# print(StudentOne.name)
# print(StudentOne.roll)
# StudentOne.studentDetails()
# StudentTwo.studentDetails()

#Modify Object Property
StudentTwo.name = 'Riya'
StudentOne.studentDetails()
StudentTwo.studentDetails()

#delete object property
# print(StudentOne.__dict__)
# del StudentOne.roll
# print(StudentOne.__dict__)

# del StudentOne
# print(StudentOne)