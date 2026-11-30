# Ainazik Abdunabieva
# CSS 225 Final Project
# Chapter 3: The Issyk-Kul Clue

def talkToHistorian():
    print("A local historian tells Aizat about her family history.")


def examinePhoto():
    print("Aizat examines a torn photograph.")

    while True:
        answer = input("Is the mountain house location clear? (yes/no): ").strip().lower()

        if answer == "yes":
            return
        elif answer == "no":
            print("The historian explains where the mountain house is.")
        else:
            print("Please enter yes or no.")


def chooseDestination():
    while True:
        choice = input("Return to Bishkek or investigate the house? (return/investigate): ").strip().lower()

        if choice == "return":
            return 2
        elif choice == "investigate":
            return 4

        print("Please choose return or investigate.")


def chapter3(player):
    print("\nChapter 3: The Issyk-Kul Clue")
    print("Aizat reaches Issyk-Kul.")

    talkToHistorian()
    examinePhoto()

    player.show_inventory()

    return chooseDestination()
