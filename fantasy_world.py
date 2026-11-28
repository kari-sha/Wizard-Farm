#!/usr/bin/python3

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
        ? The Undecisive -- failed checks more than 10 times


    Dragon:
        Parent of the Dragons -- collect all dragon types
    
    Unicorn:
        My little Unicorn -- collect all types of unicorns

    Plant:
        Veganismus -- feed a cornivorous plant with plants
        Zombie Plant -- feed a herbivore plant with meat

    Animal:
        Creator -- come up with a new animal type
        Darwin -- create an evolution for a normal animal

    Trade:
        Merchant I -- exchange or sell one pet
        Merchant II -- exchange or sell 10 pets
    

    Secret:
    Player creation:
        The Creative One -- use any of the standard titles

    Mastery:
        Creature Whisperer -- typing 100 for 1-10 scale

    Unlocked all secret achievements:
        No secrets -- unlock all secret achievements

    
    SECRET TEMPLATE:
    print("*** Secret Achievement Unlocked! ***")
    print(f"Category '{Achievements.NAME.value}'")
    print(f"*** New Badge '{Achievements.NAME.value}' ", end='')
    print("was added to the collection ***\n")
    """
    CHOSEN_ONE = "The Chosen One"

    # SECRET ACHIEVEMENTS;
    REBEL = "Rebel"
    CREATIVE = "The Creative One"

class Achievements:
        def __init__(self) -> None:
            self.player_achievements = []
            self.secret_achievements = []
            self.new_achievement = "None"

    # Having a list with all achievements and .pop()
    # until the list is empty


"""class Farm(Player, Achievements):
    def __init__(self) -> None:
        super().__init__(player_name, title)
        # ????
        self.day = 0
"""
class Player(Achievements):
    def __init__(self, player_name: str, title: str) -> None:
        super().__init__()
        self.player_name = player_name
        self.title = title

        common_titles = [
            "Mr", "Mrs", "Ms", "Dr", "Prof", "Queen", "King"]

        if (self.title in common_titles) \
            and (AchievementsList.CREATIVE.value not in self.player_achievements):
           # self.new_achievement = AchievementsList.CREATIVE.value
            self.secret_achievements.append(AchievementsList.CREATIVE.value)
            print("\n*** Secret Achievement Unlocked! ***")
            print(f"Category '{AchievementsList.CREATIVE.value}'")
            print(f"*** New Badge '{AchievementsList.CREATIVE.value}' ", end='')
            print("was added to the collection ***\n")


    def player_info(self) -> None:
        print("Name: ", self.title, self.player_name)
        print("Achievements collected ", end='')
        print("-"*10)
        print(f"{len(self.player_achievements)} / TOTAL: ")
        print("{- ", end='')
        print(*self.player_achievements, sep=", ", end='')
        print(" -}")
        print("-"*10)
        print("Secret Achievements collected ", end='')
        print(f"{len(self.secret_achievements)} / TOTAL: ")
        print("{~ ", end='')
        print(*self.secret_achievements, sep=", ", end='')
        print(" ~}")


    def rules(self) -> None:
      #  print("\nTEEEEST", self.secret_achievements, "\n\n")
       
        print("=== Welcome to the Fantasy Farm! ===")
        print("|| You are a wizard who is looking for pets ||")
        print("+++ Some rules +++")
        print(" ... \n")
        while True:
        # Handle achievements
            answer = input("Do you accept terms and conditions? [y/n]: ")
            if answer == "n" \
                and AchievementsList.REBEL.value not in self.secret_achievements:
                #self.new_achievement = AchievementsList.REBEL.value
                self.secret_achievements.append(AchievementsList.REBEL.value)
                print("*** Secret Achievement Unlocked! ***")
                print(f"Category '{AchievementsList.REBEL.value}'")
                print(f"*** New Badge '{AchievementsList.REBEL.value}' ", end='')
                print("was added to the collection ***\n")
            elif answer != "y":
                print("Yes or no? Y or N? y or n?")
            else:
            #    print("\nTEEEEST", self.secret_achievements, "\n\n")
                break
            continue
            

    def introduction(self) -> None:
        availiable_powers = ["water", "fire", "earth", "air"]

        # self.player_name = input("Your name is ")
        self.farm_name = input("Cast the Farm name: ")

        while True:
            print("Pick a special power: ", end='')
            print(*availiable_powers, sep=', ', end= ' ')
            print("or mystery ~power will pick YOU instead~")
            self.special_powers = input()
            if self.special_powers == "mystery":
                print("\n...Your power is...", end="")
                self.special_powers = random.choice(availiable_powers)
                print(f"{self.special_powers.capitalize()}!")

                self.player_achievements.append(AchievementsList.CHOSEN_ONE.value)
                print("\n*** Achievement Unlocked! ***")
                print(f"*** New badge '{AchievementsList.CHOSEN_ONE.value}'", end='')
                print("was added to the collection ***\n")
            elif self.special_powers not in availiable_powers:
                print("Wizard Hint: Choose one from the list\n")
                continue
            else:
                print(f"Your power is {self.special_powers.capitalize()}!\n")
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
                    and Category.WHISPERER.value not in self.secret_achievements:
                    self.secret_achievements.append(Category.WHISPERER.value)
                    print("*** Secret Achievement Unlocked! ***")
                    print(f"Category '{Category.WHISPERER.value}'")
                    print(f"*** New Badge '{Category.WHISPERER.value}' ", end='')
                    print("was added to the collection ***\n")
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
    def __init__(self, creature_type: str, creature_name: str, age: int=0) -> None:
        self.creature_type = creature_type
        self.creature_name = creature_name
        self.age = age

    def show(self) -> None:
        print("Creature Type: ", self.creature_type)

    def aging(self) -> None:
        while True:
            try:
                new_age = int(input("How many days have passed? "))
            except ValueError:
                print("Wizards of Eternity are unhappy.")
                print("Wizard Hint: Time is measured in numbers only.\n")
            else:
                self.age += new_age
                print(f"{self.creature_name.capitalize()} has aged by {new_age} days.")
                # Years?
                print(f"It is now {self.age} days old.\n")
                break

    def trade(self) -> None:
        pass


class Dragon(Pets):
    def __init__(self, creature_type: str, creature_name: str, age: int=0, dragon_type: str="fire") -> None:
        super().__init__(creature_type, creature_name, age)
        self.creature_type = "Dragon"
        self.dragon_type = dragon_type
        # Achievement


class Unicorn(Pets):
    def __init__(self, creature_type: str, creature_name: str, age: int=0) -> None:
        super().__init__(creature_type, creature_name, age)
        self.creature_type = "Unicorn"
        # Achievement

    def show(self) -> None:
        print("Unicorn creature type: ", self.creature_type)

    # They cannot be older than something?
   

if __name__ == "__main__":
    print(" <i>New Game</i>\n")

    """player_name = input("C̙a̩ͧs̲ť a n̐a͖m̈e̠: ")
    title = input("C̅a͆sͥt͉ͤ yo͆u̘ͯr̈ tͦi̋t̏l̺͆e̅:̩̽ ")

    player1 = Player(player_name, title)
    player1.player_info()
    player1.rules()
    player1.introduction()
    player1.player_info()
"""

    dragon_name = input("\nYour new dragon is called: ")
    dragon_types = ["fire", "bone", "ice"]
    dragon_type = random.choice(dragon_types)
    dragon_obj = Dragon(dragon_name, dragon_type)
    dragon_obj.show()
    dragon_obj.aging()

    unicorn_obj = Unicorn("Unicorni", "uni")
    unicorn_obj.show()
    unicorn_obj.aging()
    unicorn_obj.aging()


