# Ainazik Abdunabieva
# November 25, 2026
# Problem 2: Compare the sum of two numbers to 10
def checkSum(a, b):
    total = a + b

    if total > 10:
        print("The sum is greater than 10.")
    elif total < 10:
        print("The sum is less than 10.")
    else:
        print("The sum is equal to 10.")

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

checkSum(a, b)
