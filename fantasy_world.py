#!/usr/bin/python3


import random
import time
from enum import Enum
from abc import ABC, abstractmethod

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
            time.sleep(0.2)
            print("\033[32m\n.=============== !!")
            print("|    A̮̿ch͖i͋ẻ̖v̱e̤m͚ēn͕͐t U͎nͥlo̭ͣc͖͋kedͭ!")
            print(f"|    *** New badge '{achievement_title}' ", end='')
            print("was added to the collection ***\n\033[0m\033[36m")
            time.sleep(0.3)

        def secret_unlock(self, achievement_title: str) -> None:
            self.secret_achievements.append(achievement_title)
            time.sleep(0.2)
            print("\033[34m\n.=============== ¡¡")
            print("|    Se̮̽c͖re̩t̠ͮ A̎c̤͆h̝͒ie̪vͦe̺m̞̊e̎n̍t̑ U̲ͦn̠̽lͯo̭ckͬed͉̅!")
            print(f"|    *** New Badge '{achievement_title}' ", end='')
            print("was added to the collection ***\033[0m\033[36m\n")
            time.sleep(0.3)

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
            print("\033[0m\033[36m")

        def list_achievements(self) -> list[str]:
            return self.player_achievements

        def list_secret(self) -> list[str]:
            return self.secret_achievements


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
        time.sleep(1)
        print("\n\033[33m.---------- ¡¡\n" \
        "|\n"
        "|      We̼l͇ͩco̹̐me̲ W̗i̻̽zͧa̦ṛ͛dͅ!̍ͅ\n" \
        "|")
        print("|      You are a wizard who is looking for companions.\n" \
        "|")
        print("|      Your goal is to take care of your pets\n" \
        "|      while collecting achievements.\n" \
        "|\n" \
        "|      You are controlling everything with a keyboard.\n" \
        "|\n" \
        "|      Further instructions will be given to you along the way.\n" \
        "|\n" \
        "|      Be nice and check out different options.\n" \
        "|\n" \
        "|      Ad͆d͔it͐i̪ȏn̳̿a̤l:̄ T͒r̃y̓ brḛ̾a̻ki̮̔ng͕ t̂h̼̆e͂ͅ g͕aḿ̩ḛ̒ a̓n̲͛d re̗͛p͚͋o̓r͎͋t b̼̊u̯g̦s.͕\n" \
        "|\n" \
        ".---------- !!\033[0m\033[36m\n")
        if not self.accepted:
            while True:
                print("\033[36m.–––––––––––")
                print("|      ")
                answer = input("|      \033[37mDo you accept ṱ̂e̔r͔ms̩ and co̬ͦnd͍it̲i̟oň̰s̬? [y/n]: \033[0m\033[36m")
                if answer == "n" \
                    and AchievementsList.REBEL.value \
                        not in self.new_achievement.list_secret():
                    self.new_achievement.secret_unlock(AchievementsList.REBEL.value)
                elif answer != "y":
                    print(
                        "\n\033[36m .––––––––––––––––––––––––––––––––––––––––." \
                        "\n[\033[35m        Yes or no? Y or N? y or n?        \033[0m\033[36m]" \
                        "\n ˚––––––––––––––––––––––––––––––––––––––––˚\n")
                else:
                    print()
                    self.accepted = True
                    break
                continue
            

    def introduction(self) -> None:
        availiable_powers = ["water", "fire", "earth", "air"]
        while True:
            self.farm_name = input("|      \033[37mCaͤs̜t̟ ẗ̪he̒ F̔a̒rm̫ n̲a͉͛m̫ͥe:̹ \033[0m\033[36m")
            if not self.farm_name:
                print(
                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[37m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Farm name cannot be empty   \033[0m\033[36m]" \
                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            print("|      ")
            print(".––––––––––")
            count = 0
            break

        while True:
            print("\n.––––––––––")
            print("|      ")
            print("|      \033[37mPick a special power: \033[34mwͤa̎̋ṱ̂̃eͥ̋rͥ, \033[31mfi̖͊̄rͧͭe͛̆ͅ, \033[32meͤa̼͓ͩ̉rt̒h̪̲ͮ, \033[37mai͕̎ͦr̺̰͆̀ ", end='')
            print("\033[36mor \033[35mm̺y̭ś͙̜t̔er͙͂̋y̮ \033[0m~power will pick \033[35mY͎̽O̳̯͌U̪\033[0m instead~\033[0m\033[36m")
            self.special_powers = input("|      ")
            if self.special_powers == "mystery":
                print("|      ")
                print("|      \033[37m.̻̊.͓.̟̃͋Ÿ̮o̍u̗̩ͮr͈͇̄ p̋o̤w̦̜e̜̲͛ͭr̪͚ͫͬ i̭̒s̄...\033[0m\033[36m", end="")
                self.special_powers = random.choice(availiable_powers)
                print(f"{self.special_powers.capitalize()}!")

                time.sleep(0.3)
                self.new_achievement.unlock(AchievementsList.CHOSEN_ONE.value)
                time.sleep(0.7)

            elif self.special_powers not in availiable_powers:
                count += 1
                print(
                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[35m        Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Choose one from the list        \033[0m\033[36m]" \
                    "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––˚\n")
                if count == 3:
                    self.new_achievement.unlock(AchievementsList.UNDECISIVE.value)
                continue
            else:
                print("|      ")
                print(f"|      \033[37mYͩo̠ur͌ p̘̋o͗w̓er iͭš {self.special_powers.capitalize()}!\033[0m\033[36m")
                print("|      ")
            break

        print(".––––––––––")
        print("|      ")
        print("|      \033[37mHow well can you handle m̥a̭gͨi͂c̤a͗l̲̍ creatures?\033[0m\033[36m")
        while True:
            try:
                experience = int(input("|      On a scale from 1-10: "))
            except ValueError:
                print(
                    "\n\033[36m .––––––––––––––––––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[35m     Wizards are furious. You tried to deceive the scale    \033[0m\033[36m]" \
                    "\n[\033[35m           Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Only numbers are accepted           \033[0m\033[36m]" \
                    "\n ˚––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            else:
                print("|      ")
                if experience == 100 \
                    and AchievementsList.WHISPERER.value not in self.new_achievement.list_secret():
                    self.new_achievement.secret_unlock(AchievementsList.WHISPERER.value)
                elif 8 < experience <= 10:
                    print(f"|      \033[31mC͇̱̏at̟͌͛e̯͑ͮg̾ͧo͉r̰̤y̥̝̋ '{Category.MASTER.value}'\033[0m\033[36m")
                elif 6 < experience <= 8:
                    print(f"|      \033[33mC̥͛a̦ͭt̟̏e͙go̊r̠y͖͊ '{Category.ADVANCED.value}'\033[0m\033[36m")
                elif 3 < experience <= 6:
                    print(f"|      \033[32mCaͪt̟ͮe̠g͉o͔ͯr͛y̙ '{Category.LEARNER.value}'\033[0m\033[36m")
                elif 0 < experience <= 3:
                    print(f"|      \033[37mC̮̃a͍t͕egoṙ͓y̖̔ '{Category.BEGINNER.value}'\033[0m\033[36m")
                else:
                    print(
                        "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Please pick an availiable number    \033[0m\033[36m]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––˚")
                    continue
                break


    def show_progress(self) -> None:
        self.day += 1
        if "Parent of the Dragon" in self.new_achievement.player_achievements:
            self.creatures.append("D̟̼͌̆ŕ̰̻ͩa̻͎gͯ̍o̗̼ͥǹ̩̂ͅš̰̠")
        if "My Little Unicorn" in self.new_achievement.player_achievements:
            self.creatures.append("Ȕͅni̠c͖ͥ͑ͅȍ̠r̫̩ͪn̖s̘")
        if "First Seedling" in self.new_achievement.player_achievements:
            self.creatures.append("P̼̼͐l͎ǎ̞̅n̄t͔̍sͣ̿")
        if "Creator" in self.new_achievement.player_achievements:
            self.creatures.append("Anĩ̲͚̌m̥al̎s̗͕͒")

        if len(self.creatures) > 10:
            self.farm_level = 3
        elif len(self.creatures) > 5:
            self.farm_level = 2
        elif len(self.creatures) == 0:
            self.farm_level = 0
        else:
            self.farm_level = 1
        print(
            "\n\033[33m  ._______________________________." \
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
            "\n     !______________________________!\033[0m"
        )

        print(
            "\n\033[32m .–––––––––––– *" \
            "\n[    Ṅa̲̭ͬ̐m͖ͦͅe̫̽͌ͅ:", self.title, self.player_name
            )
        self.new_achievement.show_achievements()


class Pets(ABC):
    def __init__(self, player: Player, creature_type: str, \
                 creature_name: str, age: int=0) -> None:
        self.player = player
        self.creature_type = creature_type
        self.creature_name = creature_name
        self.age = age
        self.snacks = 1
        self.ress = 0

    @abstractmethod
    def show(self) -> None:
        print("|    \033[37mCreature Type:\033[0m\033[36m", self.creature_type)

    @abstractmethod
    def aging(self) -> None:
        while True:
            print(f"|    \033[37mHow much has {self.creature_name} aged?\033[0m\033[36m", end=" ")
            try:
                new_age = int(input())
            except ValueError:
                print("\n" \
                      "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––––––––––." \
                      "\n[\033[35m           Wizards of Eternity are unhappy           \033[0m\033[36m]" \
                      "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Time is measured in numbers only    \033[0m\033[36m]" \
                      "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            else:
                self.age += new_age
                print(f"\n|    \033[37m{self.creature_name} has aged by {new_age} days.\033[0m\033[36m")
                if self.creature_type == "Plant" and self.age > 128:
                    print("|    \033[37mPlant cannot be that old. Magically decresing age to 0.\033[0m\033[36m")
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
                    print(f"|    \033[37mIt is now {self.age} days old.\n\033[0m\033[36m")
                    break

    @abstractmethod
    def feed(self, opt: list[str]) -> None:
        # Structure of the list: Random, 1, 2, 3, Potions, Snacks, exit
        print(f"\033[36m|      \033[37mFeed your {self.creature_type}. Pick: \033[0m\033[36m")
        while True:
            if self.snacks == 1:
                print(f"|      \033[37m0. Random, 1. {opt[0]} 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]}, 5. {opt[4]} or 'exit'\033[0m\033[36m")
                options = 5
            else:
                print(f"|      \033[37m0. Random, 1. {opt[0]}, 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]} or 'exit'\033[0m\033[36m")
                options = 4
            while True:
                food_choice = input("|      \033[37mChoose: \033[0m\033[36m")
                if food_choice == "exit":
                    return None
                try:
                    food_choice = int(food_choice)
                except (ValueError, TypeError):
                    print(f"|      \033[37m{self.creature_name} is still hungry.\033[0m\033[36m")
                    print("\n" \
                        "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m\033[36m]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                else:
                    if not 0 <= food_choice <= options:
                        print("\n" \
                            "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                            "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m\033[36m]" \
                            "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                        continue
                    else:
                        break
            if food_choice == 0:
                food_choice = random.choice(opt)
                if food_choice == "Potions":
                    self.potions()
                else:
                    print(f"|      \033[37m{self.creature_name} has eaten {food_choice.lower()}.\033[0m\033[36m")
            elif food_choice == 4:
                self.potions()
            elif food_choice == 5:
                print(f"|      \033[37m{self.creature_name} quickly munched on some {opt[4].lower()}.\033[0m\033[36m")
                print("\n" \
                "\n\033[36m .––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––." \
                "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ you cannot give snacks two times in a row    \033[0m\033[36m]" \
                "\n ˚––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
                self.snacks = 0
                continue
            else:
                print(f"|      \033[37m{self.creature_name} has eaten {opt[food_choice - 1].lower()}.\033[0m\033[36m")
            self.snacks = 1
            print()
            

    def potions(self) -> None:
        effects = [
            "Invisibility", "Healing", "Happiness",
            "Anger", "Sleeping", "Nothing"
        ]
        effect = random.choice(effects)
        print(f"|      \033[32m{effect} potion is now applied.\033[0m\033[36m")
        if effect == "Invisibility":
            print(f"|      \033[32mNow you cannot see your {self.creature_type.lower()}\033[0m\033[36m")
        elif effect == "Healing":
            print(f"|      \033[32m{self.creature_name} is healed.\033[0m\033[36m")
        elif effect == "Happiness":
            print(f"|      \033[32mYour {self.creature_type.lower()} is happy!\033[0m\033[36m")
        elif effect == "Anger":
            print(f"|      \033[32mYour {self.creature_type.lower()} is angry!\033[0m\033[36m")
        elif effect == "Sleeping":
            print(f"|      \033[32m{self.creature_name} is sleeping.\033[0m\033[36m")
        else:
            print("|      \033[32mNothing happened.\033[0m\033[36m")

    @abstractmethod
    def evolution(self) -> int:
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
        print("|      \033[37mDragon Type:\033[0m\033[36m", self.dragon_type.capitalize())

    def aging(self):
        return super().aging()

    def feed(self) -> None:
        print("==== |^| ====")
        print(f"|      \033[37m{self.player.player_name}, you are in the dragon cave.\033[0m\033[36m")
        food_options = [
            "Meat", "Flowers", "Vegetables", "Potions", "Gold Coins"
        ]
        super().feed(food_options)

    def evolution(self) -> int:
        pass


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
        super().show()
        print("|      \033[37mUnicorn type:\033[0m\033[36m]", self.uni_type)

    def aging(self):
        return super().aging()
    
    def feed(self) -> None:
        print("\033[36m---- /\\ ----")
        print(f"|      \033[37m{self.player.player_name}, you are in the unicorn fields.\033[0m\033[36m")
        food_options = [
            "Clouds", "Flowers", "Vegetables", "Potions", "Apples"
        ]
        super().feed(food_options)

    def evolution(self) -> int:
        pass
   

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
        super().show()
        print(f"\033[36m|      \033[37mPlant Type: {self.plant_type}\033[0m\033[36m")

    def aging(self):
        return super().aging()

    def feed(self) -> None:
        print("\033[36m++++ {*} ++++")
        print(f"|      \033[37m{self.player.player_name}, you are in the forest.\033[0m\033[36m")
        opt = [
            "Water", "Minerals", "Sunlight", "Potions", "Bacon"
        ]
        count = 0
        print(f"|      \033[37mFeed your {self.creature_type}. Pick: \033[0m\033[36m")
        while True:
            if self.snacks == 1:
                print(f"|      \033[37m0. Random, 1. {opt[0]} 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]}, 5. {opt[4]} or 'exit'\033[0m\033[36m")
                options = 5
            else:
                print(f"|      \033[37m0. Random, 1. {opt[0]}, 2. {opt[1]}, 3. {opt[2]}, 4. {opt[3]} or 'exit'\033[0m\033[36m")
                options = 4
            while True:
                food_choice = input("|      \033[37mChoose: \033[0m\033[36m")
                if food_choice == "exit":
                    return None
                try:
                    food_choice = int(food_choice)
                except (ValueError, TypeError):
                    print(f"|      \033[37m{self.creature_name} is still hungry.\033[0m\033[36m")
                    print(
                        "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m\033[36m]" \
                        "\n ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                else:
                    if not 0 <= food_choice <= options:
                        print(
                            "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                            "\n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m\033[36m]" \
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
                    print(f"|      \033[37m{self.creature_name} has consumed {food_choice}.\033[0m\033[36m")
            elif food_choice == 4:
                self.potions()
                count += 1
            elif food_choice == 5:
                print(f"|      \033[31m{self.creature_name} has tasted {opt[4].lower()}.\033[0m\033[36m")
                print("|      \033[31mNow your plant is carnivorous.\033[0m\033[36m\n")
                print(
                    "\n .–––––––––––––––––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[35m               Now your plant is carnivorous               \033[0m\033[36m]" \
                    "\n[\033[35m     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Give it a few potions to feed it again   \033[0m\033[36m" \
                    "\n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
                self.is_carnivor = True
                if AchievementsList.VEGAN.value \
                    not in self.player.new_achievement.list_achievements():
                    self.player.new_achievement.unlock(AchievementsList.VEGAN.value)
                self.snacks = 0
                continue
            else:
                print(f"|      \033[37m{self.creature_name} has consumed {opt[food_choice - 1].lower()}.\033[0m\033[36m")
            if count > 3 and self.is_carnivor:
                print("|      \033[31mBecause of potions your plant is blooming!\033[0m\033[36m")
                print("|      \033[31mThe flower also has teeth...\033[0m\033[36m")
                self.snacks = 1
            print()

    def evolution(self) -> int:
        pass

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

    def aging(self):
        return super().aging()

    def feed(self) -> None:
        print(r".... /%\ ....")
        print(f"|      \033[37m{self.player.player_name}, you are in the shelter.\033[0m\033[36m")
        if self.is_carnivore:
            food_options = [
                "Meat", "Berries", "Sausages", "Potions", "Bones"
            ]
        else:
            food_options = [
                "Cornflakes", "Flowers", "Vegetables", "Potions", "Kausnacks"
            ]
        super().feed(food_options)

    def evolution(self) -> int:
        evolutions = [
            "Glowing", "Mysterious", "Diamond",
            "Firefly", ""
        ]
        if self.evolved:
            print(
                "\n\033[36m.––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––.\
                \n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Your animal is already in its evolved form    \033[0m\033[36m] \
                \n ˚––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            return 0
        
        if self.age < 366:
            print(
                            "\n .––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––.\
                            \n[\033[35m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Animal should be older than a year to get evolved    \033[0m\033[36m] \
                            \n ˚–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––˚")
            return 0
        evolution = random.choice(evolutions)
        self.animal_type = evolution + self.animal_type + "ling"
        print(".–––––––––––.")
        print("|      \033[32mYour new evolved animal is:\033[0m\033[36m", self.animal_type.capitalize())
        print(".–––––––––––.")
        self.player.new_achievement.unlock(AchievementsList.DARWIN.value)
        self.evolved = True
        return 1

class Loop:
    def __init__(self) -> None:
        self.player_list = []
        self.dragon_list = []
        self.unicorn_list = []
        self.plant_list = []
        self.animal_list = []
        self.pet_type = Pets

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
        print("\033[36m.––––––––––")
        print("|      ")
        while True:
            player_name = input("|      \033[37mC̙a̩ͧs̲ť a n̐a͖m̈e̠: \033[36m")
            if not player_name:
                print(
                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[37m      Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Name cannot be empty      \033[0m\033[36m]" \
                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            print("\033[36m|      ")
            title = input("|      \033[37mC̅a͆sͥt͉ͤ yo͆u̘ͯr̈ tͦi̋t̏l̺͆e̅:̩̽ \033[36m")
            print("\033[36m|      ")
            break
        self.new_player = self.create_player(player_name, title)

        self.player_list.append(self.new_player)

        self.new_player.introduction()
        print()
        self.new_player.rules()
        while True:
            inp = input(
                "\033[36m\n.__________." \
                "\n|"
                "\n\033[36m|      \033[35mList of possible actions:" \
                "\n\033[36m|      \033[37m1. Create a pet" \
                "\n\033[36m|      \033[37m2. Take care of existing pets" \
                "\n\033[36m|      \033[37m3. Get progress info" \
                "\n\033[36m|      \033[37m4. Read rules" \
                "\n\033[36m|      \033[37m5. Quit the game" \
                "\n\033[36m|      \033[35mChoose a number: "
                "\n\033[36m|"
                "\n\033[36m.__________.\n\n\033[1m"
            )
            if not self.is_valid_input(inp):
                print(
                    "\n .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[37m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m]" \
                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            else:
                choice = int(inp)
                if choice == 1:
                    self.create_pets()
                elif choice == 2:
                    while True:
                        pet_inp = input(
                                        "\033[36m\n.__________." \
                                        "\n|"
                                        "\n\033[36m|      \033[37m1. Dragons" \
                                        "\n\033[36m|      \033[37m2. Unicorns" \
                                        "\n\033[36m|      \033[37m3. Plants" \
                                        "\n\033[36m|      \033[37m4. Animals" \
                                        "\n\033[36m|      \033[37m5. Quit" \
                                        "\n\033[36m|      \033[35mChoose a number: "
                                        "\n\033[36m|"
                                        "\n\033[36m.__________.\n\n"
                                    )
                        if not self.is_valid_input(pet_inp):
                            print(
                                "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                                "\n[\033[37m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m]" \
                                "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                            continue
                        pet_choice = int(pet_inp)
                        if pet_choice == 5:
                            break
                        pet_list = self.which_pet_type(pet_choice)
                        while True:
                            print("|      \033[35mPets:\033[36m\n" \
                            "|      \033[37m", end='')
                            print(', '.join(p.creature_name for p in pet_list))
                            print("\033[36m|")
                            name = input("\033[36m|      \033[35mPick a name or 'exit': \033[0m\033[36m")
                            if name == 'exit':
                                break
                            chosen_pet = next(
                                (p for p in pet_list if p.creature_name == name.capitalize()), 
                                None
                            )
                            if chosen_pet is None:
                                print(
                                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                                    "\n[\033[37m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable option   \033[0m]" \
                                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                                continue
                            self.pet_action(chosen_pet)

                elif choice == 3:
                    self.new_player.show_progress()

                elif choice == 4:
                    self.new_player.rules()

                elif choice == 5:
                    break
                else:
                    print(
                        "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[\033[35m     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ There is no such option    \033[0m]" \
                        "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                    continue
        self.print_goodbye()

    def create_player(self, player_name: str, title: str) -> Player:
        new_player = Player(player_name, title)
        return new_player

    def create_pets(self) -> None:
        while True:
            pet = input(
                "\033[36m\n.__________." \
                "\n\033[36m|"
                "\n\033[36m|      \033[35mGet a new:" \
                "\n\033[36m|      \033[37m1. Dragon" \
                "\n\033[36m|      \033[37m2. Unicorn" \
                "\n\033[36m|      \033[37m3. Plant" \
                "\n\033[36m|      \033[37m4. Animal" \
                "\n\033[36m|      \033[37m5. Quit" \
                "\n\033[36m|      \033[35mChoose a number: " \
                "\n\033[36m|"
                "\n\033[36m.__________.\n\n"
            )
            if not self.is_valid_input(pet):
                print(
                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[37m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m]" \
                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            else:
                choice = int(pet)
                if choice == 1:
                    dr = self.create_dragon()
                    self.dragon_list.append(dr)
                    print("\033[36m.––––– +")
                    print("|      \033[37mYour Dragons:", ", ".join(d.creature_name for d in self.dragon_list))
                elif choice == 2:
                    uni = self.create_unicorn()
                    self.unicorn_list.append(uni)
                    print("\033[36m.––––– ^")
                    print("|      \033[37mYour Unicorns:", ", ".join(u.creature_name for u in self.unicorn_list))
                elif choice == 3:
                    pl = self.create_plant()
                    self.plant_list.append(pl)
                    print("\033[36m.––––– *")
                    print("|      \033[37mYour Plants:", ", ".join(p.creature_name for p in self.plant_list))
                elif choice == 4:
                    an = self.create_animal()
                    self.animal_list.append(an)
                    print("\033[36m.––––– ≤")
                    print("|      \033[37mYour Animals:", ", ".join(a.creature_name for a in self.animal_list))
                elif choice == 5:
                    break
                else:
                    print(
                        "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                        "\n[\033[37m     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ There is no such option    \033[0m]" \
                        "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                    continue

    def create_dragon(self) -> Dragon:
        print("\033[36m.––––––––––– *")
        dragon_name = input("\n|      \033[37mYour new dragon is called: ")
        dragon_types = ["fire", "bone", "ice"]
        dragon_type = random.choice(dragon_types)
        dragon_obj = Dragon(self.new_player, ..., dragon_name.capitalize(), 0, dragon_type)
        return dragon_obj

    def create_unicorn(self) -> Unicorn:
        print("\033[36m.––––––––––– *")
        unicorn_name = input("\n|      \033[37mYour new unicorn is called: ")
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
        print("\033[36m.––––––––––– *")
        plant_name = input("\n|      \033[37mYour new plant is called: ")
        plant_types = [
                "Sunflower", "Hortenzia", "Delphinium",
                "Hyacinth", "Tulip", "Daphodil"
            ]
        plant_type = random.choice(plant_types)
        plant_obj = Plant(self.new_player, ..., plant_name.capitalize(), plant_type)
        return plant_obj

    def create_animal(self) -> Animal:
        print("\033[36m.––––––––––– %")
        animal_name = input("\n|      \033[37mYour new animal is called: ")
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

    def which_pet_type(self, pet_input: int) -> list[str]:
        if pet_input == 1:
            self.pet_type = Dragon
            return self.dragon_list
        elif pet_input == 2:
            self.pet_type = Unicorn
            return self.unicorn_list
        elif pet_input == 3:
            self.pet_type = Plant
            return self.plant_list
        elif pet_input == 4:
            self.pet_type = Animal
            return self.animal_list
        else:
            return []

    def pet_action(self, chosen_pet: Pets) -> None:
        max_opt = 5 if isinstance(chosen_pet, Animal) else 4
        while True:
            if  isinstance(chosen_pet, Animal):
                action = input(
                                "\033[36m\n.__________." \
                                "\n|"
                                "\n\033[36m|      \033[37m1. Print type" \
                                "\n\033[36m|      \033[37m2. Age" \
                                "\n\033[36m|      \033[37m3. Feed" \
                                "\n\033[36m|      \033[37m4. Evolve" \
                                "\n\033[36m|      \033[37m5. Quit" \
                                "\n\033[36m|      \033[35mChoose a number: "
                                "\n\033[36m|"
                                "\n\033[36m.__________.\n\n"
                            )
            else:
                action = input(
                                "\033[36m\n.__________." \
                                "\n|"
                                "\n\033[36m|      \033[37m1. Print type" \
                                "\n\033[36m|      \033[37m2. Age" \
                                "\n\033[36m|      \033[37m3. Feed" \
                                "\n\033[36m|      \033[37m4. Quit" \
                                "\n\033[36m|      \033[35mChoose a number: "
                                "\n\033[36m|"
                                "\n\033[36m.__________.\n\n"
                            )
            if not self.is_valid_input(action):
                print(
                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[37m    Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ Pick an availiable number   \033[0m]" \
                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            if not 1 <= int(action) <= max_opt:
                print(
                    "\n\033[36m .–––––––––––––––––––––––––––––––––––––––––––." \
                    "\n[\033[37m     Ẉiza̻r͇d̼ Hͯi̲n̖t̹:̑ There is no such option    \033[0m]" \
                    "\n\033[36m ˚–––––––––––––––––––––––––––––––––––––––––––˚")
                continue
            else:
                action = int(action)
                if action == 1:
                    chosen_pet.show()
                elif action == 2:
                    chosen_pet.aging()
                elif action == 3:
                    chosen_pet.feed()
                elif action == 4 and isinstance(chosen_pet, Animal):
                    evol = chosen_pet.evolution()
                    if evol == 0:
                        continue

                else:
                    break

    def print_banner(self) -> None:
        print("\n\033[35m"
                "\n      ≥––––––––––––––––––––––––––––––––––≤" \
                "\n      /|                                |\\" \
                "\n     / |\033[37m   W̫̦ͤͫE͚̠͌L͉̜ͮ̂C̬̯̏̄OM̝̦ͬE̋ T͇O̠͔ Tͪ̆H̆Ë͕̦͌ W̙͉̑͐IͬZ͖̲̉A̱̪̿R̳͂̒D͚̳͊ͦ F̬ͅA̗̽ͩR̘͖M͈ͦ   \033[0m\033[35m| \\"
                "\n ___/  |                                |  \\___" \
                "\n \\    >–––––––––––––––––––––––––––––––––<     /" \
                "\n /___/                                   \\____\\\033[0m")

        print()
        print("         ", end="")
        input('Preͭs͇̅s̭ e̲nt̳eͮͅr͉̓ ť̝o̍ s̠ͨta̭r̂t t̟he̬ g̯aͫme')
        print()

    def print_goodbye(self) -> None:
        print(
            "\n\033[35m           ≥––––––––––––––––––––––≤" \
            "\n           /|                    |\\" \
            "\n          / |\033[37m   Ṣ̵̣̜̾͊ẹ̵̲̜̏̽ͮͅe̸͓ y͎̟͉̋ö̸̙̙̝̍ͣͥű͈̲̪ l̝̩̻͕ͨ̃̔̍á̧͋̀̒t̫̘͉̪͛e̵͕̳͙͙ŗ͇̹̣̰!̬̻͎̉ͫ̆   \033[0m\033[35m| \\"
            "\n      ___/  |                    |  \\___" \
            "\n      \\    >––––––––––––––––––––––<     /" \
            "\n      /___/                        \\____\\"
            "\033[0m\n\n\n")





if __name__ == "__main__":
    try:
        game = Loop()
        game.main_loop()
    except KeyboardInterrupt:
        print("\n\033[36m"
        "\n      ≥–––––––––––––––––––––––––––––––––––––––––––––––≤" \
        "\n     / |\033[35m   W̦iz̋a̲ͥrd H̖ͦi͕͐nt͎͗: Magical ctrl+C intervention  \033[0m\033[36m| \\"
        "\n ___/  |\033[35m                 C you later!                \033[0m\033[36m|  \\___" \
        "\n \\    >–––––––––––––––––––––––––––––––––––––––––––––––<     /" \
        "\n /___/                                                 \\____\\\033[0m")
