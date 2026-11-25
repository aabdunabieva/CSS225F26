# Ainazik Abdunabieva
# November 25, 2026
#Problem 2: Write a Python function to check whether a number is in a #a given range. Use
#range(1,10). Print whether the number is in or not#in a range
def checkRange(n):
    if n in range(1, 10):
        print(n, "is in the range")
    else:
        print(n, "is not in the range")


# Sample function calls
checkRange(5)  # in the range
checkRange(10)  # not in the range (upper bound is excluded)
checkRange(0)  # not in the range