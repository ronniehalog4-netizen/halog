class Car_rbh:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_car_rbh(self):
        print(self.brand, self.model, self.year)

car1_rbh = Car_rbh("Toyota", "Corolla", 2020)
car1_rbh.display_car_rbh()
