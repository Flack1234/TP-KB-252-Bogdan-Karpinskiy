class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"

c1 = Car("Toyota", "Camry", 2022)
c2 = Car("BMW", "X5", 2023)

print(c1)
print(c2)
