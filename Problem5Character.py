# Ainazik Abdunabieva
# November 25, 2026
# Problem 5: Check if a character can complete tasks
class character:
    def __init__(self, nickname, weapons, weaknesses):
        self.nickname = nickname
        self.weapons = weapons
        self.weaknesses = weaknesses

    def get_model(self):
        return self.nickname

    def get_year(self):
        return self.weapons

    def get_color(self):
        return self.weaknesses

    def profile(self):
        return self.nickname, self.weapons, self.weaknesses

player1 = character('', '', '')
player1.nickname = 'Dragon Slayer'
player1.weapons = ['pan', 'paper', 'idea', 'rope', 'groceries']
player1.weaknesses = ['slow']
for item in player1.weapons:
    print("Item: ", item)

for debuff in player1.weaknesses:
    print("Debuff: ", debuff)

print()

def checkTask(player, taskName, needed, forbidden):

    hasItems = True
    for item in needed:
        if item not in player.weapons:
            hasItems = False
            print("  Missing item:", item)

    noDebuffs = True
    for debuff in forbidden:
        if debuff in player.weaknesses:
            noDebuffs = False
            print("  Has debuff:", debuff)

    if hasItems and noDebuffs:
        print(taskName, "-> CAN be done")
    else:
        print(taskName, "-> CANNOT be done")
    return hasItems and noDebuffs

# Task 1: Climb a mountain - needs rope, coat, first aid kit; cannot have slow
checkTask(player1, "Task 1: Climb a mountain",
          ['rope', 'coat', 'first aid kit'], ['slow'])
# Task 2: Cook a meal - needs pan, groceries; cannot have small
checkTask(player1, "Task 2: Cook a meal",
          ['pan', 'groceries'], ['small'])
# Task 3: Write a book - needs pen, paper, idea; cannot have confusion
checkTask(player1, "Task 3: Write a book",
          ['pen', 'paper', 'idea'], ['confusion'])