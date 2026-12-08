#!/usr/bin/python3

# achievements
# rules
# fonts where else needed
# colors for some words
# Game loop \> opt 2
# At the end not pass empty strings?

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
        The Undecisive -- failed checks more than 3 times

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
    UNICORN_1 = "My Little Unicorn"
    GARDENER = "First Seedling"
    CREATOR = "Creator"

    RESSURECT = "Back to Life"
    VEGAN = "Lieber Vegan"
    DARWIN = "Darwin"
    NOSECRETS = "No Secrets"

    # SECRET ACHIEVEMENTS;
    REBEL = "Rebel"
    CREATIVE = "The Creative One"
    WHISPERER = "Creature Whisperer"
    ZOMBIE = "Zombie Plant"


class Achievements:
        TOTAL = 10
        TOTAL_SECRET = 4
        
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

            if len(self.secret_achievements) == self.TOTAL_SECRET:
                self.player_achievements.append(AchievementsList.NOSECRETS.value)

        def show_achievements(self) -> None:
            print(".", "-"*10)
            print("|    Achievements collected ", end='')
            print(f"{len(self.player_achievements)} / {self.TOTAL}: ")
            print("|    {- ", end='')
            print(*self.player_achievements, sep=", ", end='')
            print(" -}")

            print(".", "-"*10)
            print("|    Secret Achievements collected ", end='')
            print(f"{len(self.secret_achievements)} / {self.TOTAL_SECRET}: ")
            print("|    {~ ", end='')
            print(*self.secret_achievements, sep=", ", end='')
            print(" ~}")
            print(".", "-"*10)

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
        self.day = 0
        self.creatures = []
        self.accepted = False

        common_titles = [
            "Mr", "Mrs", "Ms", "Dr", "Prof", "Queen", "King"]

        if (self.title in common_titles) \
            and (AchievementsList.CREATIVE.value not in self.new_achievement.list_secret()):
            self.new_achievement.secret_unlock(AchievementsList.CREATIVE.value)


    def rules(self) -> None:
        print("=== Welcome Wizard! ===")
        print("|| You are a wizard who is looking for pets ||")
        print("+++ Some rules +++")
        print(" ... \n")
        if not self.accepted:
            while True:
            # Handle achievements
                print(".–––––––––––")
                print("|      ")
                answer = input("|      Do you accept ṱ̂e̔r͔ms̩ and co̬ͦnd͍it̲i̟oň̰s̬? [y/n]: ")
                if answer == "n" \
                    and AchievementsList.REBEL.value \
                        not in self.new_achievement.list_secret():
                    self.new_achievement.secret_unlock(AchievementsList.REBEL.value)
                elif answer != "y":
                # print("|      Yes or no? Y or N? y or n?")
                    print(
                        "\n .––––––––––––––––––––––––––––––––––––––––." \
                        "\n[        Yes or no? Y or N? y or n?        ]" \
                        "\n ˚––––––––––––––––––––––––––––––––––––––––˚\n")
                else:
                    print()
                    self.accepted = True
                    break
                continue
            

    def introduction(self) -> None:
        availiable_powers = ["water", "fire", "earth", "air"]
        self.farm_name = input("|      Caͤs̜t̟ ẗ̪he̒ F̔a̒rm̫ n̲a͉͛m̫ͥe:̹ ")
        print("|      ")
        print(".––––––––––")
        count = 0

        while True:
            print("\n.––––––––––")
            print("|      ")
            print("|      Pick a special power: wͤa̎̋ṱ̂̃eͥ̋rͥ, fi̖͊̄rͧͭe͛̆ͅ, eͤa̼͓ͩ̉rt̒h̪̲ͮ, ai͕̎ͦr̺̰͆̀", end='')
            print("or m̺y̭ś͙̜t̔er͙͂̋y̮ ~power will pick Y͎̽O̳̯͌U̪ instead~")
            self.special_powers = input("|      ")
            if self.special_powers == "mystery":
                print("|      ")
                print("|      .̻̊.͓.̟̃͋Ÿ̮o̍u̗̩ͮr͈͇̄ p̋o̤w̦̜e̜̲͛ͭr̪͚ͫͬ i̭̒s̄.̼.͖͈.͖͚͌ͪ", end="")
                self.special_powers = random.choice(availiable_powers)
                print(f"{self.special_powers.capitalize()}!")

                self.new_achievement.unlock(AchievementsList.CHOSEN_ONE.value)

            elif self.special_powers not in availiable_powers:
                count += 1
                #print("Wizard Hint: Choose one from the list\n")
                print(
                    "\n .–––––––––––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[        Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Choose one from the list        ]" \
                    "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––˚\n")
                if count == 3:
                    self.new_achievement.unlock(AchievementsList.UNDECISIVE.value)
                continue
            else:
                print("|      ")
                print(f"|      Yͩo̠ur͌ p̘̋o͗w̓er iͭš {self.special_powers.capitalize()}!")
                print("|      ")
            break

        print(".––––––––––")
        print("|      ")
        print("|      How well can you handle m̥a̭gͨi͂c̤a͗l̲̍ creatures?")
        while True:
            try:
                experience = int(input("|      On a scale from 1-10: "))
            except ValueError:
                #print("Wizards are furious. You tried to deceive the scale")
                #print("Wizard Hint: only numbers are accepted")
                print(
                    "\n .––––––––––––––––––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[     Wizards are furious. You tried to deceive the scale    ]" \
                    "\n[           Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Only numbers are accepted           ]" \
                    "\n ˚––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            else:
                print("|      ")
                if experience == 100 \
                    and AchievementsList.WHISPERER.value not in self.new_achievement.list_secret():
                    self.new_achievement.secret_unlock(AchievementsList.WHISPERER.value)
                elif 8 < experience <= 10:
                    print(f"|      C͇̱̏at̟͌͛e̯͑ͮg̾ͧo͉r̰̤y̥̝̋ '{Category.MASTER.value}'")
                elif 6 < experience <= 8:
                    print(f"|      C̥͛a̦ͭt̟̏e͙go̊r̠y͖͊ '{Category.ADVANCED.value}'")
                elif 3 < experience <= 6:
                    print(f"|      Caͪt̟ͮe̠g͉o͔ͯr͛y̙ '{Category.LEARNER.value}'")
                elif 0 < experience <= 3:
                    print(f"|      C̮̃a͍t͕egoṙ͓y̖̔ '{Category.BEGINNER.value}'")
                else:
                    #print(f"Wizard Hint: {self.player_name}, please choose a number from 1 to 10")
                    print(
                        "\n .–––––––––––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Please pick an availiable number    ]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––˚")
                    continue
                print("|      ")
                print(".__________ …")
                break


    def show_progress(self) -> None:
        self.day += 1
       # print(f"== Diary Day {self.day} ===")
        # Having separate lists?
        #self.creatures = Loop.my_pets(self)
        if "Parent of the Dragon" in self.new_achievement.player_achievements:
            self.creatures.append("D̟̼͌̆ŕ̰̻ͩa̻͎gͯ̍o̗̼ͥǹ̩̂ͅš̰̠")
        if "My Little Unicorn" in self.new_achievement.player_achievements:
            self.creatures.append("Ȕͅni̠c͖ͥ͑ͅȍ̠r̫̩ͪn̖s̘")
        if "First Seedling" in self.new_achievement.player_achievements:
            self.creatures.append("P̼̼͐l͎ǎ̞̅n̄t͔̍sͣ̿")
        if "Creator" in self.new_achievement.player_achievements:
            self.creatures.append("Anĩ̲͚̌m̥al̎s̗͕͒")


      
      #  print(f"Your creature friends: {self.creatures}")
       # print(f"Number of creatures: {len(self.creatures)}")
        # Depends on the number of creatures and average level of the animals
        if len(self.creatures) > 10:
            self.farm_level = 3
        elif len(self.creatures) > 5:
            self.farm_level = 2
        elif len(self.creatures) == 0:
            self.farm_level = 0
        else:
            self.farm_level = 1
       # print(f"Level of the Farm: {self.farm_level}")
      #  print("Wizard Hint: The more pets you have, the higher is the level of your farm.")
       # print(f"Last unlocked achievement: {self.achievements[-1]}")
        print(
            "\n  ._______________________________." \
            "\n /  /\\                            \\" \
            "\n(() )|                             \\" \
            f"\n ˚…˚/|        D̬̃i̘a͕r̝̉y̐ D̝͐a͙y {self.day}           |" \
            "\n     |                              |" \
            "\n     |       Lͮe̼̎v̀el̤ oͩf̒ t͔̄h͙͛e F̦ͭa̓ͅrm͎ͩ:̌     |" \
            f"\n     |             {self.farm_level}", end="")
        print("                |" \
            "\n     |                              |" \
            "\n     |                              |" \
            "\n     |      N̝̽űm͂ber̂ o͔f cͣre͇͌a͍tͅur̬ͩe̘ͭs̠:̞    |" \
            f"\n     |             {len(self.creatures)}                |" \
            "\n     |                              |" \
            "\n     |     Y̝ou̙r cre̳͗aͮt̐ur̾e̥͊ f͚̐ři̺e͈ͭn͋d̑s͍͌:   |" \
            "\n     !______________________________!"
        )
        for i in self.creatures:
            print("\n            ", i)

        print(
            "\n     .______________________________." \
            "\n     |                              |" \
            "\n     !______________________________!"
        )

        print(
            "\n .–––––––––––– *" \
            "\n[    Ṅa̲̭ͬ̐m͖ͦͅe̫̽͌ͅ:", self.title, self.player_name
            )
        self.new_achievement.show_achievements()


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
        print("|    Creature Type:", self.creature_type)

    def aging(self) -> None:
        while True:
            print(f"|    How much has {self.creature_name} aged?", end=" ")
            try:
                new_age = int(input())
            except ValueError:
               # print("Wizards of Eternity are unhappy.")
                print("\n" \
                      "\n .–––––––––––––––––––––––––––––––––––––––––––––––––––." \
                      "\n[           Wizards of Eternity are unhappy           ]" \
                      "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Time is measured in numbers only    ]" \
                      "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––˚")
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
                    print("\n" \
                        "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   ]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                else:
                    if not 0 <= food_choice <= options:
                        print("\n" \
                            "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                            "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   ]" \
                            "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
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
                print("\n" \
                "\n .––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––." \
                "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ you cannot give snacks two times in a row    ]" \
                "\n ˚––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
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
        if "Parent of the Dragon" not in self.player.new_achievement.player_achievements:
            self.player.new_achievement.unlock(AchievementsList.DRAGON_1.value)
        self.snacks = 1

    def show(self) -> None:
        super().show()
        print("|      Dragon Type:", self.dragon_type.capitalize())

    def feed(self) -> None:
        print("==== |^| ====")
        print(f"|      {self.player.player_name}, you are in the dragon cave.")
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
        if "My Little Unicorn" not in self.player.new_achievement.player_achievements:
            self.player.new_achievement.unlock(AchievementsList.UNICORN_1.value)

    def show(self) -> None:
        print("|      Unicorn type:", self.uni_type)

    def feed(self) -> None:
        print("---- /\\ ----")
        print(f"|      {self.player.player_name}, you are in the unicorn fields.")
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
        if "First Seedling" not in self.player.new_achievement.player_achievements:
            self.player.new_achievement.unlock(AchievementsList.GARDENER.value)

    def show(self) -> None:
        print(f"|      Plant Type: {self.plant_type}")

    def feed(self) -> None:
        print("++++ {*} ++++")
        print(f"|      {self.player.player_name}, you are in the forest.")
        opt = [
            "Water", "Minerals", "Sunlight", "Potions", "Bacon"
        ]
        count = 0
        print(f"|      Feed your {self.creature_type}. Pick:")
        while True:
            if self.snacks == 1:
                print(f"|      0. Random, 1. {opt[0]} 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]}, 5. {opt[4]} or 'exit'")
                options = 5
            else:
                print(f"|      0. Random, 1. {opt[0]}, 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]} or 'exit'")
                options = 4
            while True:
                food_choice = input("|      Choose: ")
                if food_choice == "exit":
                    return None
                try:
                    food_choice = int(food_choice)
                except (ValueError, TypeError):
                    print(f"|      {self.creature_name} is still hungry.")
                    print(
                        "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   ]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                else:
                    if not 0 <= food_choice <= options:
                        print(
                            "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                            "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   ]" \
                            "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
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
                print(f"|      {self.creature_name} has tasted {opt[4].lower()}.")
                print("|      Now your plant is carnivorous.\n")
                #print("|      Wizard Hint: give it a few potions to feed it again.")
                print(
                    "\n .–––––––––––––––––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[               Now your plant is carnivorous               ]" \
                    "\n[     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Give it a few potions to feed it again   ]" \
                    "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
                self.is_carnivor = True
                if AchievementsList.VEGAN.value \
                    not in self.player.new_achievement.list_achievements():
                    self.player.new_achievement.unlock(AchievementsList.VEGAN.value)
                self.snacks = 0
                continue
            else:
                print(f"{self.creature_name} has consumed {opt[food_choice - 1].lower()}.")
            if count > 3 and self.is_carnivor:
                print("|      Because of potions your plant is blooming!")
                print("|      The flower also has teeth...")
                self.snacks = 1
            print()


class Animal(Pets):
    def __init__(self, player: Player, creature_type: str, \
                 creature_name: str, animal_type: str, age: int=0) -> None:
        super().__init__(player, creature_type, creature_name, age)
        self.creature_type = "Animal"
        self.animal_type = animal_type
        if "Creator" not in self.player.new_achievement.player_achievements:
            self.player.new_achievement.unlock(AchievementsList.CREATOR.value)
        self.is_carnivore = False
        self.evolved = False

        carnivors = [
            "Wolf", "Crocodile", "Bear",
            "Tiger", "Owl"
        ]
        if self.animal_type in carnivors:
            self.is_carnivore = True

    def show(self) -> None:
        super().show()
        print(f"|      Animal Type: {self.animal_type.capitalize()}\n")

    def feed(self) -> None:
        print(r".... /%\ ....")
        print(f"|      {self.player.player_name}, you are in the shelter.")
        if self.is_carnivore:
            food_options = [
                "Meat", "Berries", "Sausages", "Potions", "Bones"
            ]
        else:
            food_options = [
                "Cornflakes", "Flowers", "Vegetables", "Potions", "Kausnacks"
            ]
        super().feed(food_options)

    def evolution(self) -> None:
        evolutions = [
            "Glowing", "Mysterious", "Diamond",
            "Firefly", ""
        ]
        if self.evolved:
            raise ValueError(
                "\n.––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––.\
                \n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Your animal is already in its evolved form    ] \
                \n ˚––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            #raise ValueError(f"|      Wizard Hint: {self.creature_name} is already in its evolved form")
        
        if self.age < 366:
            raise ValueError(
                            "\n .––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––.\
                            \n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Animal should be older than a year to get evolved    ] \
                            \n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            #raise ValueError("|      Wizard Hint: Animal should be older than a year to get evolved")
        evolution = random.choice(evolutions)
        self.animal_type = evolution + self.animal_type + "ling"
        print(".–––––––––––.")
        print("|      Your new evolved animal is:", self.animal_type.capitalize())
        print(".–––––––––––.")
        self.player.new_achievement.unlock(AchievementsList.DARWIN.value)
        self.evolved = True

class Loop:
    def __init__(self) -> None:
        self.player_list = []
        self.dragon_list = []
        self.unicorn_list = []
        self.plant_list = []
        self.animal_list = []

    def my_pets(self) -> list[str]:
        my_pets_dict = {
            "Dragons:": self.dragon_list,
            "Unicorns:": self.unicorn_list,
            "Plants": self.plant_list,
            "Animals:": self.animal_list,
        }
        self.all_pets = self.dragon_list + self.unicorn_list + self.plant_list + self.animal_list
        return self.all_pets
  
    def main_loop(self) -> None:
        self.print_banner()
        print(".––––––––––")
        print("|      ")
        player_name = input("|      C̙a̩ͧs̲ť a n̐a͖m̈e̠: ")
        print("|      ")
        title = input("|      C̅a͆sͥt͉ͤ yo͆u̘ͯr̈ tͦi̋t̏l̺͆e̅:̩̽ ")
        print("|      ")
        self.new_player = self.create_player(player_name, title)

        self.player_list.append(self.new_player)

        self.new_player.introduction()
        print()
        self.new_player.rules()
        while True:
            inp = input(
                "\033[36m\n.__________." \
                "\n|"
                "\n\033[36m|      \033[35mList of possible actions:\033[1m" \
                "\n\033[36m|      \033[37m1. Create a pet\033[1m" \
                "\n\033[36m|      \033[37m2. Take care of existing pets\033[1m" \
                "\n\033[36m|      \033[37m3. Get progress info\033[1m" \
                "\n\033[36m|      \033[37m4. Read rules\033[1m" \
                "\n\033[36m|      \033[37m5. Quit the game\033[1m" \
                "\n\033[36m|      \033[35mChoose a number: \033[1m"
                "\n\033[36m|"
                "\n\033[36m.__________.\n\n\033[1m"
            )
            if not self.is_valid_input(inp):
                print(
                    "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   ]" \
                    "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            else:
                choice = int(inp)
                if choice == 1:
                    self.create_pets()
            #    elif choice == 2:
                    # show, feed, age
                    # how to get the exact objects from the list

                elif choice == 3:
                    self.new_player.show_progress()
                #    self.new_player.player_info()

                elif choice == 4:
                    self.new_player.rules()

                elif choice == 5:
                    break
                else:
                    print(
                        "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ There is no such option    ]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                    continue
        self.print_goodbye(self.new_player)

    def create_player(self, player_name: str, title: str) -> Player:
        new_player = Player(player_name, title)
        return new_player

    def create_pets(self) -> None:
        while True:
            pet = input(
                "\033[36m\n.__________." \
                "\n\033[36m|"
                "\n\033[36m|      \033[35mGet a new:\033[1m" \
                "\n\033[36m|      \033[37m1. Dragon\033[1m" \
                "\n\033[36m|      \033[37m2. Unicorn\033[1m" \
                "\n\033[36m|      \033[37m3. Plant\033[1m" \
                "\n\033[36m|      \033[37m4. Animal\033[1m" \
                "\n\033[36m|      \033[37m5. Quit\033[1m" \
                "\n\033[36m|      \033[35mChoose a number: \033[1m" \
                "\n\033[36m|"
                "\n\033[36m.__________.\n\n\033[1m"
            )
            if not self.is_valid_input(pet):
                print(
                    "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   ]" \
                    "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            else:
                choice = int(pet)
                if choice == 1:
                    dr = self.create_dragon()
                    self.dragon_list.append(dr.creature_name)
                    print(".––––– +")
                    print("|      Your Dragons:", ", ".join(d for d in self.dragon_list))
                elif choice == 2:
                    uni = self.create_unicorn()
                    self.unicorn_list.append(uni.creature_name)
                    print(".––––– ^")
                    print("|      Your Unicorns:", ", ".join(u for u in self.unicorn_list))
                elif choice == 3:
                    pl = self.create_plant()
                    self.plant_list.append(pl.creature_name)
                    print(".––––– *")
                    print("|      Your Plants:", ", ".join(p for p in self.plant_list))
                elif choice == 4:
                    an = self.create_animal()
                    self.animal_list.append(an.creature_name)
                    print(".––––– ≤")
                    print("|      Your Animals:", ", ".join(a for a in self.animal_list))
                elif choice == 5:
                    break
                else:
                    print(
                        "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ There is no such option    ]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                    continue

    def create_dragon(self) -> Dragon:
        print(".––––––––––– *")
        dragon_name = input("\n|      Your new dragon is called: ")
        dragon_types = ["fire", "bone", "ice"]
        dragon_type = random.choice(dragon_types)
        dragon_obj = Dragon(self.new_player, ..., dragon_name.capitalize(), 0, dragon_type)
        return dragon_obj

    def create_unicorn(self) -> Unicorn:
        print(".––––––––––– *")
        unicorn_name = input("\n|      Your new unicorn is called: ")
        unicorn_colors = [
            "white", "black", "brown",
            "golden", "glowing", "silver"]
        unicorn_breed = [
            "Pegasus", "Unicorn", "Alicorn"
        ]
        unicorn_type = random.choice(unicorn_colors) + " " + random.choice(unicorn_breed)
        unicorn_obj = Unicorn(self.new_player, ..., unicorn_name.capitalize(), unicorn_type)
        return unicorn_obj

    def create_plant(self) -> Plant:
        print(".––––––––––– *")
        plant_name = input("\n|      Your new plant is called: ")
        plant_types = [
                "Sunflower", "Hortenzia", "Delphinium",
                "Hyacinth", "Tulip", "Daphodil"
            ]
        plant_type = random.choice(plant_types)
        plant_obj = Plant(self.new_player, ..., plant_name.capitalize(), plant_type)
        return plant_obj

    def create_animal(self) -> Animal:
        animal_name = input("\n|      Your new animal is called: ")
        animal_types = [
            "Wolf", "Crocodile", "Cow", "Bear",
            "Donkey", "Goat", "Tiger", "Owl",
            "Zebra", "Capybara"
        ]
        animal_type = random.choice(animal_types)
        animal_obj = Animal(self.new_player, ..., animal_name.capitalize(), animal_type)
        return animal_obj

    def is_valid_input(self, inp: int) -> bool:
        try:
            int(inp)
            return True
        except ValueError:
            return False

    def print_banner(self) -> None:
        print("\n\033[35m"
                "\n      ≥––––––––––––––––––––––––––––––––––≤" \
                "\n      /|                                |\\" \
                "\n     / |   W̫̦ͤͫE͚̠͌L͉̜ͮ̂C̬̯̏̄OM̝̦ͬE̋ T͇O̠͔ Tͪ̆H̆Ë͕̦͌ W̙͉̑͐IͬZ͖̲̉A̱̪̿R̳͂̒D͚̳͊ͦ F̬ͅA̗̽ͩR̘͖M͈ͦ   | \\"
                "\n ___/  |                                |  \\___" \
                "\n \\    >–––––––––––––––––––––––––––––––––<     /" \
                "\n /___/                                   \\____\\\033[0m")

        print()
        print("         ", end="")
        input('Preͭs͇̅s̭ e̲nt̳eͮͅr͉̓ ť̝o̍ s̠ͨta̭r̂t t̟he̬ g̯aͫme')
        print()

    def print_goodbye(self, new_player: Player) -> None:
        # player info
        #new_player.player_info()
        print(
            "\n\033[35m           ≥––––––––––––––––––––––≤" \
            "\n           /|                    |\\" \
            "\n          / |   Ṣ̵̣̜̾͊ẹ̵̲̜̏̽ͮͅe̸͓ y͎̟͉̋ö̸̙̙̝̍ͣͥű͈̲̪ l̝̩̻͕ͨ̃̔̍á̧͋̀̒t̫̘͉̪͛e̵͕̳͙͙ŗ͇̹̣̰!̬̻͎̉ͫ̆   | \\"
            "\n      ___/  |                    |  \\___" \
            "\n      \\    >––––––––––––––––––––––<     /" \
            "\n      /___/                        \\____\\"
            "\033[0m\n\n\n")





if __name__ == "__main__":
    print(" <i>New Game</i>\n")

    try:
        game = Loop()
        game.main_loop()
    except KeyboardInterrupt:
        print("\n\033[36m"
        "\n      ≥–––––––––––––––––––––––––––––––––––––––––––––––≤" \
        "\n     / |   W̦iz̋a̲ͥrd H̖ͦi͕͐nt͎͗: Magical ctrl+C intervention  | \\"
        "\n ___/  |                 C you later!                |  \\___" \
        "\n \\    >–––––––––––––––––––––––––––––––––––––––––––––––<     /" \
        "\n /___/                                                 \\____\\\033[0m")

    """player1 = Player(player_name, title)

    player1.player_info()
    player1.rules()
    player1.introduction()
    player1.player_info()
    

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


    animal_name = input("\nYour new animal is called: ")
    animal_types = [
        "Wolf", "Crocodile", "Cow", "Bear",
        "Donkey", "Goat", "Tiger", "Owl",
        "Zebra", "Capybara"
    ]
    animal_type = random.choice(animal_types)
    animal_obj = Animal(player1, ..., animal_name.capitalize(), animal_type)
    animal_obj.show()
    animal_obj.feed()
    animal_obj.aging()
    try:
        animal_obj.evolution()
    except ValueError as error:
        print(error)"""



