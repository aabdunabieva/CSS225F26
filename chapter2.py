# Ainazik Abdunabieva
# CSS 225 Final Project
# Chapter 2: The Antique Shop

def talkToShopOwner(player):
    print("The nervous shop owner gives Aizat an old receipt.")
    player.has_receipt = True


def examineReceipt():
    while True:
        answer = input("Check the front or back of the receipt? ").strip().lower()

        if answer == "back":
            print("Aizat finds an address in Issyk-Kul.")
            return

        print("Ask more questions and recheck the receipt.")


def chooseDestination():
    while True:
        choice = input("Return to the village or follow the clue? (return/follow): ").strip().lower()

        if choice == "return":
            return 1
        elif choice == "follow":
            return 3

        print("Please choose return or follow.")


def chapter2(player):
    print("\nChapter 2: The Antique Shop")
    print("Aizat visits an antique shop in Bishkek.")

    talkToShopOwner(player)
    examineReceipt()

    player.show_inventory()

    return chooseDestination()
