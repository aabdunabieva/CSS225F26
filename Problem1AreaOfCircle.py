# Ainazik Abdunabieva
# November 25, 2026
# Problem 1: Write a function areaOfCircle(r) which returns the area of a
# circle of radius r.


import math
def areaOfCircle(r):
    return math.pi * r ** 2
# Ask the user for the radius
radius = float(input("Enter the radius: "))
# Display the area
print("Area of the circle:", areaOfCircle(radius))