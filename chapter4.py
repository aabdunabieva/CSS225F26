# Ainazik Abdunabieva
# CSS 225 Final Project
# Chapter 4: The Mountain House

def searchKey(player):
    while True:
        place = input("Search the shelf or the drawer? ").strip().lower()

        if place == "drawer":
            print("Aizat finds a small key.")
            player.has_key = True
            return

        print("Search another part of the room.")


def readNotebook():
    print("The notebook reveals that Emil is a dishonest collector.")


def openBox(player):
    while True:
        choice = input("Open the locked box? (yes/no): ").strip().lower()

        if choice == "yes":
            if player.has_key:
                print("Aizat uses the key and recovers the silver ornament.")
                player.has_ornament = True
                player.show_inventory()
                return 5
            else:
                print("Aizat needs a key to open the box.")

        elif choice == "no":
            print("Aizat leaves the house.")
            return 3

        else:
            print("Please enter yes or no.")


def chapter4(player):
    print("\nChapter 4: The Mountain House")
    print("Aizat enters the old mountain house.")

    searchKey(player)
    readNotebook()

    return openBox(player)
