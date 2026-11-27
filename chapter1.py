# Ainazik Abdunabieva
# November 27, 2026
# Chapter 1: The Missing Letter

def readLetter():
    print("Aizat reads her grandfather's letter.")

def talkToGrandmother():
    print("Grandmother tells Aizat about a collector named Emil.")

def searchMap():
    while True:
        place = input("Search the desk or the cupboard? ").lower()
        if place == "cupboard":
            print("Aizat found the map!")
            return
        print("Search the house again.")

def chapter1():
    print("Chapter 1: The Missing Letter")
    print("Aizat arrives in her village.")
    readLetter()
    talkToGrandmother()
    searchMap()
    print("Aizat travels to Bishkek.")
    return 2
