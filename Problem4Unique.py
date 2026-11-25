# Ainazik Abdunabieva
# November 25, 2026
# Problem 4: Return unique elements from a list

def uniqueList(numbers):
    unique = []                  # new list to hold unique values
    for x in numbers:
        if x not in unique:      # only add values not already stored
            unique.append(x)
    return unique

original = [1, 3, 3, 3, 6, 2, 3, 5]
print("Original list:", original)
print("Unique list:  ", uniqueList(original))
