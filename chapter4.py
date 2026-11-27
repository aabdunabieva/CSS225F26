# Ainazik Abdunabieva
# November 27, 2026
# Chapter 4: The Mountain House

def searchKey():
    while True:
        place = input("Search the shelf or the drawer? ").lower()
        if place == "drawer":
            print("Aizat finds a small key.")
            return
        print("Search another part of the room.")

def readNotebook():
    print("The notebook reveals that Emil is a dishonest collector.")

def openBox():
    while True:
        choice = input("Open the locked box? (yes/no): ").lower()
        if choice == "yes":
            print("Aizat uses the key and recovers the silver ornament.")
            return 5
        elif choice == "no":
            print("Aizat leaves the house.")
            return 3
        print("Please enter yes or no.")

def chapter4():
    print("Chapter 4: The Mountain House")
    print("Aizat enters the old mountain house.")
    searchKey()
    readNotebook()
    return openBox()
