# Ainazik Abdunabieva
# November 25, 2026
# Write a Python function to multiply all the numbers in a list. Use list [5, 2, 7,-1]
def multiplyList(numbers):
    result = 1

    # Multiply each number in the list
    for number in numbers:
        result = result * number

    return result

numbers = [5, 2, 7, -1]
print(multiplyList(numbers))