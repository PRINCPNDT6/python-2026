order_size =  input("Enter What Size dou prefer: ").lower()

if order_size not in ["small",  "meduim", "large"]:
    print("Invalid Order") 
    exit()

extra_shot = input("Enter Extra Shot or not (Yes/No): ").lower()

if order_size == 'small':
    coffee_price =  40
elif order_size == 'medium':
    coffee_price = 80
elif order_size == 'large':
    coffee_price = 150

extra_shot_price = 20

if extra_shot == "Yes":
    total = coffee_price+extra_shot_price
    bill_details = f" {order_size} Coffee: ${coffee_price} \n Extra Shot: $20\n Your Charge: ${total}"
else:
    total = coffee_price
    bill_details = f" {order_size} Coffee: ${coffee_price} \n and no Extra Shot \n  Your Charge: ${total}"

print(bill_details)