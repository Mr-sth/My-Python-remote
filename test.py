class car:
    def __init__(self, brand, name):
        self.__brand = brand
        self.name = name

    def get_brand(self):
        return self.__brand

    def set_brand(self, brand):
        if brand == 'America':   
            print(f"American Cars not allowed.")
        else:
            self.__brand = brand   

    def display(self):
        print(f"Full name = {self.__brand} {self.name}")  

class ElectricCar(car):
    def __init__(self, brand, name, battery_size):
        super().__init__(brand, name)
        self.battery_size = battery_size
    def display(self):
        print(f"Car Brand = {self.get_brand()}, car name = {self.name}, battery size = {self.battery_size}")

car2 = ElectricCar('BYD','Dolphine','1200')
car2.display()
car2.set_brand('America')
car2.display()
