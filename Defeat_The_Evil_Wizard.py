import random

class Character:
    
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.shield_active = False
        
    def attack(self, opponent):
        damage = random.randint(
            int(self.attack_power * 0.8),
            int(self.attack_power * 1.2)
        )
        
        if opponent.shield_active:
            print(f"{opponent.name}'s Divine shield blocks the attack!")
            opponent.shield_active = False
            return
        
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
            
    def heal(self):
            heal_amount = random.randint(20, 40)
            
            if self.health + heal_amount > self.max_health:
                heal_amount = self.max_health - self.health 
                
            self.health += heal_amount
            print(f"{self.name} heals for {heal_amount}! "
                  f"Health: {self.health}/{self.max_health}")
            
    def display_stats(self):
            print(f"{'='*30}")
            print(f"   {self.name}'s Stats")
            print(f"   Health:       {self.health}/{self.max_health}")
            print(f"   Attack Power: {self.attack_power}")
            print(f"{'='*30}")
            
            
class Warrior(Character):
    
    def __init__(self, name):
        super(). __init__(name, health=140, attack_power=25)
        
    def power_strike(self, opponent):
        damage = random.randint(
            int(self.attack_power * 1.5),
            int(self.attack_power * 2.5)
        )
        if opponent.shield_active:
            print(f"{opponent.name}'s Divine shield blocks Power Strike!")
            opponent.shield_active = False
            return
        opponent.health -= damage
        print(f"{self.name} uses Power Strike on {opponent.name} for {damage} damage!")
        
    def war_cry(self):
        self.attack_power += 10
        print(f"{self.name} lets out a War Cry!  "
              f"Attack Power increased to {self.attack_power}!")
    
    
class Mage(Character):
    
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
        
    def fireball(self, opponent):
        damage = random.randint(50, 70)
        if opponent.shield_active:
            print(f"{opponent.name}'s Divine shield blocks the Fireball!")
            opponent.shield_active = False
            return
        opponent.health -= damage
        print(f"{self.name} launches a Fireball at {opponent.name} "
              f"for {damage} damage!")
        
    def arcane_shield(self):
        bonus_health = 30
        self.health = min(self.health + bonus_health, self.max_health)
        print(f"{self.name} conjures an Arcane Shield! "
              f"Restored {bonus_health} health. "
              f"Health: {self.health}/{self.max_health}")
        
        
class Archer(Character):
    
    def __init__(self, name):
        super().__init__(name, health=115, attack_power=28)
        self.evading = False
        
    def quick_shot(self, opponent):
        print(f"{self.name} fires two quick arrows!")
        self.attack(opponent)
        if opponent.health > 0:
            self.attack(opponent)
            
    def evade(self):
        self.evading = True
        print(f"{self.name} prepares to evade the next attack!")
        
        
class Paladin(Character):

    def __init__(self, name):
        super().__init__(name, health=130, attack_power=22)
        
    def holy_strike(self, opponent):
        damage = random.randint(
            int(self.attack_power * 1.3),
            int(self.attack_power * 2.0)
        )
        if opponent.shield_active:
            print(f"{opponent.name}'s Divine Shield blocks Holy Strike!")
            opponent.shield_active = False
            return
        opponent.health -= damage
        print(f"{self.name} calls down a Holy Strike on "
              f"{opponent.name} for {damage} damage!")
        
    def divine_shield(self):
        self.shield_active = True
        print(f"{self.name} raises a Divine Shield! "
              f"The next attack will be blocked!")
    
    
class EvilWizard(Character):
    
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)
        
    def regenerate(self):
        if self.health < self.max_health:
            self.health = min(self.health + 5, self.max_health)
            print(f"{self.name} regenerates 5 health! "
                  f"Health: {self.health}/{self.max_health}")
            
    def dark_blast(self, opponent):
        damage = random.randint(20, 35)
        if opponent.evading if hasattr(opponent, 'evading') and opponent.evading else False:
            print(f"{opponent.name} evades the Dark Blast!")
            opponent.evading = True
            return
        opponent.health -= damage
        print(f"{self.name} unleashes a Dark Blast on "
              f"{opponent.name} for {damage} damage!")
        
        
def get_abilities(player):
    if isinstance(player, Warrior):
        return ["Power Strike (2x damage)", "War Cry (boost attack power)"]
    elif isinstance(player, Mage):
        return ["Fireball (50-70 damage)", "Arcane Shield (restore 30 health)"]
    elif isinstance(player, Archer):
        return ["Quick Shot (attack twice)", "Evade (dodge next attack)"]
    elif isinstance(player,Paladin):
        return ["Holy Strike, (bonus damage)", "Divine Shield (block one attack)"]
    
    
    
def use_ability(player, wizard, ability_choice):
    if isinstance(player, Warrior):
        if ability_choice == '1':
            player.power_strike(wizard)
        elif ability_choice == '2':
            player.war_cry()
            
    elif isinstance(player, Mage):
        if ability_choice == '1':
            player.fireball(wizard)
        elif ability_choice == '2':
            player.arcane_shield()
            
    elif isinstance(player, Archer):
        if ability_choice == '1':
            player.quick_shot(wizard)
        elif ability_choice == '2':
            player.evade()
            
    elif isinstance(player, Paladin):
        if ability_choice == '1':
            player.holy_strike(wizard)
        elif ability_choice == '2':
            player.divine_shield()
            
            
def create_character():
    print("\n" + "="*40)
    print( "  Welcome to Defeat the Evil Wizard!")
    print("="*40)
    print("\nChoose your character class:")
    print("1. Warrior   (Health: 140 | Attack: 25) - Power Strike, War Cry")
    print("2. Mage      (Health: 100 | Attack: 35) - Fireball, Arcane Shield")
    print("3. Archer    (Health: 115 | Attack: 28) - Quick Shot, Evade")
    print("4. Paladin   (Health: 130 | Attack: 22) - Holy Strike, Divine Shield")
    
    class_choice = input("\nEnter the number of your class choice: ")
    name = input("Enter your character's name: ")
    
    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)
    
    
def battle(player, wizard):
    print(f"\n {player.name} vs {wizard.name} - LET THE BATTLE BEGIN!  \n")
    
    while wizard.health > 0 and player.health > 0:
        
        print("\n--- YOUR TURN ---")
        print("1.  Attack")
        print("2.  Use Special Ability")
        print("3.  Heal")
        print("4.  View Stats")
        
        choice = input("\nChoose an action: ")
        
        if choice == '1':
            player.attack(wizard)
            
        elif choice == '2':
            abilities = get_abilities(player)
            print(f"\nChoose an ability:")
            print(f"1.  {abilities[0]}")
            print(f"2.  {abilities[1]}")
            ability_choice = input("Enter 1 or 2: ")
            use_ability(player, wizard, ability_choice)
            
        elif choice == '3':
            player.heal()
            
        elif choice == '4':
            player.display_stats()
            
        else:
            print("Invalid choice. Turn skipped!")
            
        if wizard.health <= 0:
            break
        
        print(f"\n--- {wizard.name.upper()}'S TURN ---")
        wizard.regenerate()
        
        if random.random() < 0.3:
            wizard.dark_blast(player)
        else:
            if hasattr(player, 'evading') and player.evading:
                print(f"{player.name} evades the wizards attack!")
                player.evading = False
            else:
                wizard.attack(player)
                
        if player.health <= 0:
            break
        
        
        
    print("\n" + "="*40)
    if wizard.health <= 0:
        print(f" VICTORY! {player.name} has defeated {wizard.name}!")    
        print(f"The kingdom is saved. You are a legend!")
    else:
        print(f" DEFEAT! {player.name} has been defeated by {wizard.name}!")
        print(f"The darkness spreads... Try again, hero.")
    print("="*40)
    
    
    
def main():
    
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player,wizard)
    
    
    
if __name__ == "__main__":
    main()
       
    
    