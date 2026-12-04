"""

@version: v1.0

Simple RPG game written in Python3.

"""

classes = {
    "Warrior": {
        "hp": 150,
        "mana": 50,
        "defense": 35,
    },

    "Mage": {
        "hp": 125,
        "mana": 150,
        "defense": 15,
    },

    "Bandit": {
        "hp": 75,
        "mana": 125,
        "defense": 10,
    },

    "Paladin": {
      "hp": 175,
      "mana": 35,
      "defense": 45,
    }
}

class_choices = {
    "0": "Warrior",
    "1": "Mage",
    "2": "Bandit",
    "3": "Paladin"
}

while True:
    try:
        name = input("Enter name for a human, who will save the world: ").strip()

        if name.isdigit() or not name.isalpha():
            raise ValueError("Invalid name")

        name = name.capitalize()
        break

    except ValueError as e:
        print(f"Please enter a valid name. {e}")

print(f"Welcome to the world :) {name}")

while True:
    print(f"""
    The world of Valheim has been seized by a dragon of darkness.

    You must defeat it {name}, hero — but first, choose your class.  
    
    """)
    break

while True:
    player_answer = input("""
    Choose your class:
    
    [0] - Warrior
    [1] - Mage
    [2] - Bandit
    [3] - Paladin
    
    > """)

    if player_answer in class_choices:
        name = class_choices[player_answer]
    else:
        print("Please enter a valid class")

    stats = {
        "Hero-name": name,
        "Your class:": name,
        "HP:": classes[name]["hp"],
        "Mana:": classes[name]["mana"],
        "Defense:": classes[name]["defense"],
    }

    print(stats)

    break