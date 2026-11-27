# Ainazik Abdunabieva
# November 27, 2026
# Connect the five chapters of Aizat's adventure

from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5

# Each chapter returns the number of the next chapter.
current = 1
while current != 0:
    if current == 1:
        current = chapter1()
    elif current == 2:
        current = chapter2()
    elif current == 3:
        current = chapter3()
    elif current == 4:
        current = chapter4()
    elif current == 5:
        current = chapter5()

print("The End")
