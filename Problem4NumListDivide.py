# Ainazik Abdunabieva
# November 27, 2026
# Problem 4: Create a list of numbers divisible by 10

tens = []
counter = 0


while counter < 50:
    if counter % 10 == 0:
        tens.append(counter)

    counter = counter + 1

print(tens)