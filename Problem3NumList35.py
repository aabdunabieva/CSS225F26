# Ainazik Abdunabieva
# November 27, 2026
# Problem 3: Add numbers until the sum is greater than 100

numbers = []
total = 0

# Ask for numbers until the total exceeds 100
while total <= 100:
    number = int(input("Enter a number: "))
    numbers.append(number)
    total = total + number

print("Numbers:", numbers)
print("Total:", total)