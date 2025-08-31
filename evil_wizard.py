import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)  # randomize attack
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self):
        heal_amount = random.randint(15, 25)
        if self.health < self.max_health:
            self.health = min(self.max_health, self.health + heal_amount)
            print(f"{self.name} heals for {heal_amount} HP. Current health: {self.health}/{self.max_health}")
        else:
            print(f"{self.name}'s health is already full!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")


# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def power_strike(self, opponent):
        damage = self.attack_power + random.randint(10, 20)
        opponent.health -= damage
        print(f"{self.name} uses Power Strike on {opponent.name} for {damage} damage!")

    def shield_block(self):
        print(f"{self.name} raises their shield, reducing the next attack by half!")
        return 0.5  # damage reduction multiplier


# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def fireball(self, opponent):
        damage = self.attack_power + random.randint(5, 15)
        opponent.health -= damage
        print(f"{self.name} casts Fireball for {damage} damage!")

    def arcane_shield(self):
        print(f"{self.name} conjures a magical barrier, blocking the next attack completely!")
        return 0  # damage reduction multiplier


# Archer class (inherits from Character)
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=20)

    def quick_shot(self, opponent):
        damage1 = random.randint(10, 15)
        damage2 = random.randint(10, 15)
        total = damage1 + damage2
        opponent.health -= total
        print(f"{self.name} uses Quick Shot and hits twice for {total} damage!")

    def evade(self):
        print(f"{self.name} prepares to evade the next attack!")
        return -1  # special code meaning 'dodge completely'


# Paladin class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)

    def holy_strike(self, opponent):
        damage = self.attack_power + random.randint(15, 25)
        opponent.health -= damage
        print(f"{self.name} uses Holy Strike for {damage} holy damage!")

    def divine_shield(self):
        print(f"{self.name} activates Divine Shield, taking no damage from the next attack!")
        return 0  # immune


# Evil Wizard class
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        regen = 5
        self.health = min(self.max_health, self.health + regen)
        print(f"{self.name} regenerates {regen} health! Current health: {self.health}")


# Character creation
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    while True:  # keep asking until valid
        class_choice = input("Enter the number of your class choice: ")
        if class_choice in ['1', '2', '3', '4']:
            break
        else:
            print("⚠ Invalid choice. Please enter 1, 2, 3, or 4.")

    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)

# Battle system
def battle(player, wizard):
    damage_reduction = 1  # normal by default
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        # keep asking until valid input
        while True:
            choice = input("Choose an action (1-4): ")
            if choice in ['1', '2', '3', '4']:
                break
            else:
                print("⚠ Invalid choice. Please enter 1, 2, 3, or 4.")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            if isinstance(player, Warrior):
                damage_reduction = player.shield_block()
                player.power_strike(wizard)
            elif isinstance(player, Mage):
                damage_reduction = player.arcane_shield()
                player.fireball(wizard)
            elif isinstance(player, Archer):
                evade_code = player.evade()
                if evade_code == -1:
                    damage_reduction = evade_code
                player.quick_shot(wizard)
            elif isinstance(player, Paladin):
                damage_reduction = player.divine_shield()
                player.holy_strike(wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            wizard.display_stats()

        if wizard.health > 0:
            print("\n--- Wizard's Turn ---")
            wizard.regenerate()
            damage = random.randint(wizard.attack_power - 5, wizard.attack_power + 5)
            
            # apply player defense mechanics
            if damage_reduction == 0:  # immune
                print(f"{player.name} blocks the attack completely!")
            elif damage_reduction == 0.5:  # half damage
                damage = damage // 2
                player.health -= damage
                print(f"{wizard.name} attacks {player.name} for {damage} reduced damage!")
            elif damage_reduction == -1:  # evade
                print(f"{player.name} evades the attack completely!")
            else:  # normal
                player.health -= damage
                print(f"{wizard.name} attacks {player.name} for {damage} damage!")

            damage_reduction = 1  # reset after use

        if player.health <= 0:
            print(f"{player.name} has been defeated by {wizard.name}! Game Over.")

def main():
    print("🧙‍♂️ Welcome to the Evil Wizard Battle Game! 🧙‍♀️")
    player = create_character()
    wizard = EvilWizard("Malakar the Malevolent")
    print(f"\nA wild {wizard.name} appears!")
    battle(player, wizard)


if __name__ == "__main__":
    main()