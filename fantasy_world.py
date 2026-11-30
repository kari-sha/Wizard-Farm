#!/usr/bin/python3

# At the end not pass empty strings?
# Number of pets counter
# Health bars
# Display all methods
# Menu and banners
# Achievements manager, list all possible achievements with XXXX
# Animal evolution
# Having main function with smaller calls

import random
from enum import Enum

class Category(Enum):
    MASTER = "Master"
    ADVANCED = "Advanced"
    LEARNER = "Learner"
    BEGINNER = "Beginner"
    # Secret title:
    WHISPERER = "Creature Whisperer"


class AchievementsList(Enum):
    """
    Player creation:
        Multiplexer -- create multiple players

    Introduction:
        The chosen one -- for picking mystery option
        The Undecisive -- failed checks more than 10 times

    Dragon:
        Parent of the Dragon -- get your first dragon
        Scale Collector -- collect 5 dragons
    
    Unicorn:
        My little Unicorn -- get your first unicorn
        Universal Collector -- collect 5 unicorns

    Plant:
        Gardener -- get your first plant
        Lieber Vegan -- feed meat to a plant
        Back to Life -- reset plant's age

    Animal:
        Creator -- get your first animal
        Darwin -- create an evolution for a standard animal

    Trade:
        Merchant I -- exchange or sell one pet
        Merchant II -- exchange or sell 10 pets
    

    Secret:
    Player creation:
        The Creative One -- use any of the standard titles

    Mastery:
        Creature Whisperer -- typing 100 for 1-10 scale

    Rebel:
        Rebel -- say no to terms and conditions

    Careless:
        Zombie Plant -- resurrect a plant twice

    Unlocked all secret achievements:
        No secrets -- unlock all secret achievements

    
    SECRET TEMPLATE:
    print("*** Secret Achievement Unlocked! ***")
    print(f"Category '{Achievements.NAME.value}'")
    print(f"*** New Badge '{Achievements.NAME.value}' ", end='')
    print("was added to the collection ***\n")
    """
    CHOSEN_ONE = "The Chosen One"
    UNDECISIVE = "Hard to pick"

    DRAGON_1 = "Parent of the Dragon"
    UNICORN_1 = "My little Unicorn"
    GARDENER = "First Seedling"

    RESSURECT = "Back to Life"
    VEGAN = "Lieber Vegan"

    # SECRET ACHIEVEMENTS;
    REBEL = "Rebel"
    CREATIVE = "The Creative One"
    WHISPERER = "Creature Whisperer"
    ZOMBIE = "Zombie Plant"


class Achievements:
        def __init__(self) -> None:
            self.player_achievements = []
            self.secret_achievements = []
            self.new_achievement = "None"

        def unlock(self, achievement_title: str) -> None:
            self.player_achievements.append(achievement_title)
            print("\n*** Achievement Unlocked! ***")
            print(f"*** New badge '{achievement_title}' ", end='')
            print("was added to the collection ***\n")

        def secret_unlock(self, achievement_title: str) -> None:
            self.secret_achievements.append(achievement_title)
            print("\n*** Secret Achievement Unlocked! ***")
            print(f"*** New Badge '{achievement_title}' ", end='')
            print("was added to the collection ***\n")

        def show_achievements(self) -> None:
            print("-"*10)
            print("Achievements collected ", end='')
            print(f"{len(self.player_achievements)} / TOTAL: ")
            print("{- ", end='')
            print(*self.player_achievements, sep=", ", end='')
            print(" -}")

            print("-"*10)
            print("Secret Achievements collected ", end='')
            print(f"{len(self.secret_achievements)} / TOTAL: ")
            print("{~ ", end='')
            print(*self.secret_achievements, sep=", ", end='')
            print(" ~}\n")

        def list_achievements(self) -> list[str]:
            return self.player_achievements

        def list_secret(self) -> list[str]:
            return self.secret_achievements

    # Having a list with all achievements and .pop()
    # until the list is empty


class Player:
    def __init__(self, player_name: str, title: str) -> None:
        super().__init__()
        self.player_name = player_name
        self.title = title
        self.new_achievement = Achievements()

        common_titles = [
            "Mr", "Mrs", "Ms", "Dr", "Prof", "Queen", "King"]

        if (self.title in common_titles) \
            and (AchievementsList.CREATIVE.value not in self.new_achievement.list_secret()):
            self.new_achievement.secret_unlock(AchievementsList.CREATIVE.value)


    def player_info(self) -> None:
        print("\nName:", self.title, self.player_name)
        self.new_achievement.show_achievements()

    def rules(self) -> None:
      #  print("\nTEEEEST", self.secret_achievements, "\n\n")
       
        print("=== Welcome Wizard! ===")
        print("|| You are a wizard who is looking for pets ||")
        print("+++ Some rules +++")
        print(" ... \n")
        while True:
        # Handle achievements
            answer = input("Do you accept terms and conditions? [y/n]: ")
            if answer == "n" \
                and AchievementsList.REBEL.value \
                    not in self.new_achievement.list_secret():
                self.new_achievement.secret_unlock(AchievementsList.REBEL.value)
            elif answer != "y":
                print("Yes or no? Y or N? y or n?")
            else:
                print()
                break
            continue
            

    def introduction(self) -> None:
        availiable_powers = ["water", "fire", "earth", "air"]
        self.farm_name = input("\nCast the Farm name: ")
        count = 0

        while True:
            print("Pick a special power: ", end='')
            print(*availiable_powers, sep=', ', end= ' ')
            print("or mystery ~power will pick YOU instead~")
            self.special_powers = input()
            if self.special_powers == "mystery":
                print("\n...Your power is...", end="")
                self.special_powers = random.choice(availiable_powers)
                print(f"{self.special_powers.capitalize()}!")

                self.new_achievement.unlock(AchievementsList.CHOSEN_ONE.value)

            elif self.special_powers not in availiable_powers:
                count += 1
                print("Wizard Hint: Choose one from the list\n")
                if count == 10:
                    self.new_achievement.unlock(AchievementsList.UNDECISIVE.value)
                continue
            else:
                print(f"\nYour power is {self.special_powers.capitalize()}!\n")
            break

        print("How well can you handle magical creatures?")
        while True:
            try:
                experience = int(input("On a scale from 1-10: "))
            except ValueError:
                print("Wizards are furious. You tried to deceive the scale")
                print("Wizard Hint: only numbers are accepted")
            else:
                if experience == 100 \
                    and AchievementsList.WHISPERER.value not in self.new_achievement.list_secret():
                    self.new_achievement.secret_unlock(AchievementsList.WHISPERER.value)
                elif 8 < experience <= 10:
                    print(f"Category '{Category.MASTER.value}'")
                elif 6 < experience <= 8:
                    print(f"Category '{Category.ADVANCED.value}'")
                elif 3 < experience <= 6:
                    print(f"Category '{Category.LEARNER.value}'")
                elif 0 < experience <= 3:
                    print(f"Category '{Category.BEGINNER.value}'")
                else:
                    print(f"Wizard Hint: {self.player_name}, please choose a number from 1 to 10")
                    continue
                break


    def show_progress(self) -> None:
        self.day += 1
        print(f"== Diary Day {self.day} ===")
        # Having separate lists?
        print(f"Your creature friends: {self.creatures}")
        print(f"Number of creatures: {len(self.creatures)}")
        # Depends on the number of creatures and average level of the animals
        print(f"Level of the Farm: {self.farm_level}")
        print(f"Last unlocked achievement: {self.achievements[-1]}")


class Pets:
    def __init__(self, player: Player, creature_type: str, \
                 creature_name: str, age: int=0) -> None:
        self.player = player
        self.creature_type = creature_type
        self.creature_name = creature_name
        self.age = age
        self.snacks = 1
        self.ress = 0

    def show(self) -> None:
        print("Creature Type:", self.creature_type)

    def aging(self) -> None:
        while True:
            print(f"How much has {self.creature_name} aged?", end=" ")
            try:
                new_age = int(input())
            except ValueError:
                print("Wizards of Eternity are unhappy.")
                print("Wizard Hint: Time is measured in numbers only.\n")
            else:
                self.age += new_age
                print(f"\n{self.creature_name} has aged by {new_age} days.")
                if self.creature_type == "Plant" and self.age > 128:
                    print("Plant cannot be that old. Magically decresing age to 0.")
                    self.age = 0
                    if AchievementsList.RESSURECT.value \
                        not in self.player.new_achievement.list_achievements():
                        self.player.new_achievement.unlock(AchievementsList.RESSURECT.value)
                    elif self.ress == 1 and AchievementsList.ZOMBIE.value \
                        not in self.player.new_achievement.list_secret():
                        self.player.new_achievement.secret_unlock(AchievementsList.ZOMBIE.value)
                    self.ress = 1
                    continue
                # Years?
                else:
                    print(f"It is now {self.age} days old.\n")
                    break

    def feed(self, opt: list[str]) -> None:
        # Structure of the list: Random, 1, 2, 3, Potions, Snacks, exit
        print(f"Feed your {self.creature_type}. Pick:")
        while True:
            if self.snacks == 1:
                print(f"0. Random, 1. {opt[0]} 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]}, 5. {opt[4]} or 'exit'")
                options = 5
            else:
                print(f"0. Random, 1. {opt[0]}, 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]} or 'exit'")
                options = 4
            while True:
                food_choice = input("Choose: ")
                if food_choice == "exit":
                    return None
                try:
                    food_choice = int(food_choice)
                except (ValueError, TypeError):
                    print(f"{self.creature_name} is still hungry.")
                    print("Wizard Hint: pick an availiable number\n")
                else:
                    if not 0 <= food_choice <= options:
                        print("Wizard Hint: pick an availiable number\n")
                        continue
                    else:
                        break
            if food_choice == 0:
                food_choice = random.choice(opt)
                if food_choice == "Potions":
                    self.potions()
                else:
                    print(f"{self.creature_name} has eaten {food_choice.lower()}.")
            elif food_choice == 4:
                self.potions()
            elif food_choice == 5:
                print(f"{self.creature_name} quickly munched on some {opt[4].lower()}.")
                print("Wizard Hint: you cannot give snacks two times in a row.")
                self.snacks = 0
                continue
            else:
                print(f"{self.creature_name} has eaten {opt[food_choice - 1].lower()}.")
            self.snacks = 1
            print()
            

    def potions(self) -> None:
        effects = [
            "Invisibility", "Healing", "Happiness",
            "Anger", "Sleeping", "Nothing"
        ]
        effect = random.choice(effects)
        print(f"{effect} potion is now applied.")
        if effect == "Invisibility":
            print(f"Now you cannot see your {self.creature_type.lower()}")
        elif effect == "Healing":
            print(f"{self.creature_name} is healed.")
        elif effect == "Happiness":
            print(f"Your {self.creature_type.lower()} is happy!")
        elif effect == "Anger":
            print(f"Your {self.creature_type.lower()} is angry!")
        elif effect == "Sleeping":
            print(f"{self.creature_name} is sleeping.")
        else:
            print("Nothing happened.")


    def trade(self) -> None:
        pass


class Dragon(Pets):
    def __init__(self, player: Player, creature_type: str, creature_name: str,\
                 age: int=0, dragon_type: str="fire") -> None:
        super().__init__(player, creature_type, creature_name, age)
        self.creature_type = "Dragon"
        self.dragon_type = dragon_type
        self.player = player
        self.player.new_achievement.unlock(AchievementsList.DRAGON_1.value)
        self.snacks = 1

    def show(self) -> None:
        super().show()
        print("Dragon Type:", self.dragon_type.capitalize())

    def feed(self) -> None:
        print("==== |^| ====")
        print(f"{self.player.player_name}, you are in the dragon cave.")
        food_options = [
            "Meat", "Flowers", "Vegetables", "Potions", "Gold Coins"
        ]
        super().feed(food_options)


class Unicorn(Pets):
    def __init__(self, player: Player, creature_type: str, \
                 creature_name: str, uni_type: str, age: int=0) -> None:
        super().__init__(player, creature_type, creature_name, age)
        self.creature_type = "Unicorn"
        self.player = player
        self.uni_type = uni_type
        self.player.new_achievement.unlock(AchievementsList.UNICORN_1.value)

    def show(self) -> None:
        print("Unicorn type:", self.uni_type)

    def feed(self) -> None:
        print("---- /\\ ----")
        print(f"{self.player.player_name}, you are in the unicorn fields.")
        food_options = [
            "Clouds", "Flowers", "Vegetables", "Potions", "Apples"
        ]
        super().feed(food_options)
   

class Plant(Pets):
    def __init__(self, player: Player, creature_type: str, \
                 creature_name: str, plant_type: str, age: int=0) -> None:
        super().__init__(player, creature_type, creature_name, age)
        self.is_carnivor = False
        self.creature_type = "Plant"
        self.plant_type = plant_type
        self.player.new_achievement.unlock(AchievementsList.GARDENER.value)

    def show(self) -> None:
        print(f"Plant Type: {self.plant_type}")

    def feed(self) -> None:
        print("++++ {*} ++++")
        print(f"{self.player.player_name}, you are in the forest.")
        opt = [
            "Water", "Minerals", "Sunlight", "Potions", "Bacon"
        ]
        count = 0
        print(f"Feed your {self.creature_type}. Pick:")
        while True:
            if self.snacks == 1:
                print(f"0. Random, 1. {opt[0]} 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]}, 5. {opt[4]} or 'exit'")
                options = 5
            else:
                print(f"0. Random, 1. {opt[0]}, 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]} or 'exit'")
                options = 4
            while True:
                food_choice = input("Choose: ")
                if food_choice == "exit":
                    return None
                try:
                    food_choice = int(food_choice)
                except (ValueError, TypeError):
                    print(f"{self.creature_name} is still hungry.")
                    print("Wizard Hint: pick an availiable number\n")
                else:
                    if not 0 <= food_choice <= options:
                        print("Wizard Hint: pick an availiable number\n")
                        continue
                    else:
                        break
            if food_choice == 0:
                food_choice = random.choice(opt[:4])
                if food_choice == "Potions":
                    self.potions()
                    count += 1
                else:
                    print(f"{self.creature_name} has consumed {food_choice}.")
            elif food_choice == 4:
                self.potions()
                count += 1
            elif food_choice == 5:
                print(f"{self.creature_name} has tasted {opt[4].lower()}.")
                print("Wizard Hint: now your plant is carnivorous.\n")
                self.is_carnivor = True
                if AchievementsList.VEGAN.value \
                    not in self.player.new_achievement.list_achievements():
                    self.player.new_achievement.unlock(AchievementsList.VEGAN.value)
                self.snacks = 0
                continue
            else:
                print(f"{self.creature_name} has consumed {opt[food_choice - 1].lower()}.")
            if count > 3 and self.is_carnivor:
                print("Because of potions your plant is blooming!")
                print("The flower also has teeth...")
                self.snacks = 1
            print()


class Animal(Pets):
    pass
# evolution



if __name__ == "__main__":
    print(" <i>New Game</i>\n")
    
    player_name = input("C̙a̩ͧs̲ť a n̐a͖m̈e̠: ")
    title = input("C̅a͆sͥt͉ͤ yo͆u̘ͯr̈ tͦi̋t̏l̺͆e̅:̩̽ ")

    player1 = Player(player_name, title)

    """player1.player_info()
    player1.rules()
    player1.introduction()
    player1.player_info()"""
    

    dragon_name = input("\nYour new dragon is called: ")
    dragon_types = ["fire", "bone", "ice"]
    dragon_type = random.choice(dragon_types)
    dragon_obj = Dragon(player1, ..., dragon_name.capitalize(), 0, dragon_type)
    dragon_obj.show()
    dragon_obj.aging()
    dragon_obj.feed()

    unicorn_name = input("\nYour new unicorn is called: ")
    unicorn_colors = [
        "white", "black", "brown",
        "golden", "glowing", "silver"]
    unicorn_breed = [
        "Pegasus", "Unicorn", "Alicorn"
    ]
    unicorn_type = random.choice(unicorn_colors) + " " + random.choice(unicorn_breed)
    unicorn_obj = Unicorn(player1, ..., unicorn_name.capitalize(), unicorn_type)
    unicorn_obj.show()
    unicorn_obj.aging()
    unicorn_obj.feed()

    plant_name = input("\nYour new plant is called: ")
    plant_types = [
            "Sunflower", "Hortenzia", "Delphinium",
            "Hyacinth", "Tulip", "Daphodil"
        ]
    plant_type = random.choice(plant_types)
    plant_obj = Plant(player1, ..., plant_name.capitalize(), plant_type)
    plant_obj.show()
    plant_obj.aging()
    plant_obj.feed()
