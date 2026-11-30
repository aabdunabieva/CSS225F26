# Ainazik Abdunabieva
# CSS 225 Final Project
# Chapter 5: The Final Decision

def showOrnament():
    print("Aizat shows the ornament and notebook to her family.")


def revealPlan():
    print("Aizat reveals the collector's plan to take the family heirloom.")
    print("She tells the village elders what happened.")


def finalDecision():
    while True:
        choice = input("Keep the ornament or donate it to a museum? (keep/donate): ").strip().lower()

        if choice == "keep":
            print("The family protects its heritage.")
            return 0

        elif choice == "donate":
            print("The heritage is shared with museum visitors.")
            return 0

        print("Please choose keep or donate.")


def chapter5(player):
    print("\nChapter 5: The Final Decision")

    if player.has_ornament:
        print("Aizat returns home with the ornament.")

        showOrnament()
        revealPlan()

        return finalDecision()

    else:
        print("Aizat must find the ornament first.")
        return 4
