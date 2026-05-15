#Classify a person's age group: Child(<13), Teenager(13-19), Adult(20-59), Senior(60+).

age = input("Give me Your age")
age_in_int = int(age)

# age = 25;

if age_in_int >= 60:
    print("Senior")
elif age_in_int >=20:
    print('Adult')
elif age_in_int == 18:
    print("You Just Became an Adult")
elif age_in_int >= 13:
    print('Teenager')
elif age_in_int >= 1:
    print('Child')
else:
    print('Invalid Age')