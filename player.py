# Ainazik Abdunabieva
# CSS 225 Final Project
# Player class

class Player:
    def __init__(self, name):
        self.name = name
        self.has_map = False
        self.has_receipt = False
        self.has_key = False
        self.has_ornament = False
        self.current_chapter = 1

    def show_inventory(self):
        print("\nInventory:")

        if self.has_map:
            print("- Map")

        if self.has_receipt:
            print("- Receipt")

        if self.has_key:
            print("- Key")

        if self.has_ornament:
            print("- Silver ornament")

        print()
