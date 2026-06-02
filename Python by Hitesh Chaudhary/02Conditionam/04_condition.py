distance = int(input("Enter Distance Please:"))
if distance < 3:
    transport = 'Walk'
elif distance < 15:
    transport = "Bike"
else:
    transport = 'Cars'

print(transport)