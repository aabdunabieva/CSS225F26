# Ainazik Abdunabieva
# November 27, 2026
# Chapter 2: The Antique Shop

def talkToShopOwner():
    print("The nervous shop owner gives Aizat an old receipt.")

def examineReceipt():
    while True:
        answer = input("Check the front or back of the receipt? ").lower()
        if answer == "back":
            print("Aizat finds an address in Issyk-Kul.")
            return
        print("Ask more questions and recheck the receipt.")

def chooseDestination():
    while True:
        choice = input("Return to the village or follow the clue? (return/follow): ").lower()
        if choice == "return":
            return 1
        elif choice == "follow":
            return 3
        print("Please choose return or follow.")

def chapter2():
    print("Chapter 2: The Antique Shop")
    print("Aizat visits an antique shop in Bishkek.")
    talkToShopOwner()
    examineReceipt()
    return chooseDestination()
