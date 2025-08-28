import random

# Base character class
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health
    
    def is_alive(self):
        return self.health > 0
    
    def status(self):
        print(f"{self.name} has {self.health} HP left.")

# Superhero class
class Superhero(Character):
    def __init__(self, name, health, power, weapon):
        super().__init__(name, health)
        self.power = power
        self.__weapon = weapon   # Encapsulation
    
    def attack_with_power(self, opponent):
        damage = random.randint(10, 25)
        print(f"{self.name} uses {self.power} ⚡ and deals {damage} damage!")
        opponent.health -= damage
    
    def attack_with_weapon(self, opponent):
        damage = random.randint(20, 40)
        print(f"{self.name} strikes with {self.__weapon} 🔥 and deals {damage} damage!")
        opponent.health -= damage
    
    def move(self):
        print(f"{self.name} soars through the skies! 🦸‍♂️")

# Villain class
class Villain(Character):
    def __init__(self, name, health, evil_plan):
        super().__init__(name, health)
        self.evil_plan = evil_plan
    
    def attack(self, opponent):
        damage = random.randint(15, 30)
        print(f"{self.name} unleashes {self.evil_plan} 😈 and deals {damage} damage!")
        opponent.health -= damage
    
    def move(self):
        print(f"{self.name} disappears into the shadows... 🌑")

# Interactive Battle

print("🦸 Welcome to the Superhero Battle Arena! ⚔️\n")

# Design your superhero
hero_name = input("Enter your Superhero's name: ")
hero_power = input("Enter your Superhero's special power: ")
hero_weapon = input("Enter your Superhero's weapon: ")

# Create hero and villain
hero = Superhero(hero_name, 120, hero_power, hero_weapon)
villain = Villain("Shadow Master", 120, "Dark Energy Strike")

print(f"\n🌟 {hero.name} has entered the arena with {hero.power} and a {hero_weapon}!")
print(f"😈 Villain {villain.name} appears, wielding {villain.evil_plan}!\n")

rounds = 1
while hero.is_alive() and villain.is_alive():
    print(f"\n--- Round {rounds} ---")
    hero.status()
    villain.status()
    
    # Player's choice
    choice = input(f"\nChoose attack for {hero.name}: (1) Power ⚡ or (2) Weapon 🔥: ")
    
    if choice == "1":
        hero.attack_with_power(villain)
    elif choice == "2":
        hero.attack_with_weapon(villain)
    else:
        print("Invalid choice! You lose your turn 😱")
    
    # Villain counterattack if alive
    if villain.is_alive():
        villain.attack(hero)
    
    rounds += 1

# Winner announcement
print("\n--- Battle Over ---")
if hero.is_alive():
    print(f"🏆 {hero.name} wins! The world is safe again! 🌍")
else:
    print(f"💀 {villain.name} triumphs! Darkness covers the world... 🌑")
 
