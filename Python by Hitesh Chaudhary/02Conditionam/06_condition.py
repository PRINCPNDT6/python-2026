password = input("Enter Your Password: ")
if len(password) < 6:
    strength = "Week"
elif len(password) < 10:
    strength = " Medium"
else:
    strength = "Strong"

print(f"Password Strength is: {strength}")