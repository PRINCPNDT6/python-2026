brand = input("Enter Car Brand: ")
model = input("Enter Car Model: ")
name = input("Enter Your Name: ")
lastname = input("Enter Your LastName: ")
Address = input("Enter ur Address: ")
price = int(input("Enter Car Price: "))
discount = float(input("Enter Discount: "))
battery_size = "85Kwh"
class Car:
    def __init__(self, brand, model, name, lastname, Address,   price, discount):
        self.brand = brand
        self.model = model
        self.name = name
        self.lastname = lastname
        self.Address = Address
        self.price = price
        self.discount = discount

    def full_name(self):
        return f"{self.name} {self.lastname}"
        # return fullname = self.name + self.lastname


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def address(self, Address):
        super().__init__(Address)
        self.Address = Address
    
    def name(self, fullname):
        super().full_name(fullname)
        self.fullname = fullname




my_tesla = ElectricCar(brand, model, battery_size)
print(my_tesla.brand)
print(my_tesla.model)
print(my_tesla.battery_size)
print(my_tesla.address().Address)
print(my_tesla.name().fullname)



# my_car = Car(brand, model, name,lastname, Address, discount, price)
# print('Car Brand is: ', my_car.brand)
# print('Car MOdel is: ', my_car.model)
# print('Owner Name is: ', my_car.name)
# print('Owner Address is: ', my_car.Address)
# print('Car Price: ', my_car.price)
# print('Discount: ', my_car.discount)
# print('Final Price: ', my_car.price-my_car.discount)

# print("first Owner: ",my_car.full_name())



# my_new_car = Car('Tata', 'Safari')
# print(my_new_car.brand)
# print(my_new_car.model)