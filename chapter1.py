# Ainazik Abdunabieva
# CSS 225 Final Project
# Chapter 1: The Missing Letter

def readLetter():
    print("Aizat reads her grandfather's letter.")


def talkToGrandmother():
    print("Grandmother tells Aizat about a collector named Emil.")


def searchMap(player):
    while True:
        place = input("Search the desk or the cupboard? ").strip().lower()

        if place == "cupboard":
            print("Aizat found the map!")
            player.has_map = True
            return

        print("Search the house again.")


def chapter1(player):
    print("\nChapter 1: The Missing Letter")
    print("Aizat arrives in her village.")

    readLetter()
    talkToGrandmother()
    searchMap(player)

    player.show_inventory()

    print("Aizat travels to Bishkek.")
    return 2

