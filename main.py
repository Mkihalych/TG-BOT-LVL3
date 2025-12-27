class Car:
    def __init__(self, year="1979", color="Белый", car_brand = "Лада"):
        self.year = year
        self.color = color
        self.car_brand = car_brand
        
    def info(self):
        return f"Марка автомобиля: {self.car_brand}, цвет: {self.color}, год выпуска: {self.year}"