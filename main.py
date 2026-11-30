# Ainazik Abdunabieva
# CSS 225 Final Project
# Main program

from player import Player
from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5


def main():
    player = Player("Aizat")

    print("Welcome to Aizat's Adventure!")
    print("Help Aizat discover her family's secret.")

    # Each chapter returns the number of the next chapter.
    while player.current_chapter != 0:
        if player.current_chapter == 1:
            player.current_chapter = chapter1(player)

        elif player.current_chapter == 2:
            player.current_chapter = chapter2(player)

        elif player.current_chapter == 3:
            player.current_chapter = chapter3(player)

        elif player.current_chapter == 4:
            player.current_chapter = chapter4(player)

        elif player.current_chapter == 5:
            player.current_chapter = chapter5(player)

    print("\nCongratulations! You completed the adventure.")
    print("The End")


if __name__ == "__main__":
    main()
