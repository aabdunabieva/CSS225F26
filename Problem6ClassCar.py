# Ainazik Abdunabieva
# November 25, 2026
# Problem 6: Add attributes and methods to the car class
# An attribute stores information about an object.
# A method is a function that belongs to a class.

class car:
    def __init__(self, model, year, color, type, manufacturer):
        self.model = model
        self.year = year
        self.color = color
        self.type = type
        self.manufacturer = manufacturer

    def get_model(self):
        return self.model

    def get_year(self):
        return self.year

    def get_color(self):
        return self.color

    def get_type(self):
        return self.type

    def get_manufacturer(self):
        return self.manufacturer

    def fullspecs(self):
        return (self.model + ' ' + str(self.year) + ' ' +
                self.color + ' ' + self.type + ' ' +
                self.manufacturer)

# Create two car objects
car1 = car("Sports", 2012, "Blue", "Coupe", "Ford")
car2 = car("Sedan", 2020, "Black", "Hybrid", "Toyota")

# Display car information
print(car1.get_color())
print(car1.get_model())
print(car2.get_color())
print(car1.get_type())
print(car2.get_type())
print(car1.get_manufacturer())
print(car2.get_manufacturer())
print(car1.fullspecs())
print(car2.fullspecs())