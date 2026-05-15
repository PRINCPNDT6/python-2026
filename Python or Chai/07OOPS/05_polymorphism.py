    
brand = input("Enter car Brand: ")
model = input("Enter car Model: ")
owner_first_name = input("Enter ur first Name: ")
owner_last_name = input("Enter ur last Name: ")




class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def Owner_Name(self, first_name, last_name):
        return first_name + last_name


  
obj1 = Car(brand, model, 1200000)
 
print(obj1.Owner_Name( owner_first_name, owner_last_name))

class Electronic(Car):
    def __init__(self, brand, model, price, battery_size):
        super().__init__(brand, model, price)
        self.battery_size = battery_size

    def Electronic_car_details(self):
        return self.brand + " " + self.model 

    

Ece_car = Electronic(brand, model, 1000000, '85kwh')
print(Ece_car.battery_size)
print(Ece_car.Electronic_car_details())




 


