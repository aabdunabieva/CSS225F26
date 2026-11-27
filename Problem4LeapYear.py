# Ainazik Abdunabieva
# November 25, 2026
# Problem 4: Check if a year is a leap year
def isLeapYear(year):

    return (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0)

# Test cases
for y in [2024, 2023, 1900, 2000, 2100, 2012]:
    print(y, "is a leap year:", isLeapYear(y))
