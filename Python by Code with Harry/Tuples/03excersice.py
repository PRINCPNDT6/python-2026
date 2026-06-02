import time

timestamp = time.strftime('%H:%M:%S')
print(timestamp)

hour = int(time.strftime('%H'))
# hour = int(input("Enter hour: "))

if(hour >= 0 and hour < 12):
    print("Good Morning Sir")
elif(hour >= 12 and hour < 17):
    print("Good Evening Sir")
else:
    print("Good Night Sir")

