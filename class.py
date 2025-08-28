# Base class
class IronMan:
    def __init__(self, suit_name, power_level, weapon):
        self.suit_name = suit_name
        self.power_level = power_level
        self.weapon = weapon

    def display_info(self):
        print(f"Suit: {self.suit_name}")
        print(f"Power Level: {self.power_level}")
        print(f"Weapon: {self.weapon}")

    def attack(self):
        print(f"{self.suit_name} attacks using {self.weapon}!")

# Subclass that inherits from IronMan
class Rescue(IronMan):
    def __init__(self, suit_name, power_level, weapon, rescue_tools):
        super().__init__(suit_name, power_level, weapon)
        self.rescue_tools = rescue_tools

    def display_info(self):
        super().display_info()
        print(f"Rescue Tools: {', '.join(self.rescue_tools)}")

    def attack(self):
        print(f"{self.suit_name} is not built for heavy combat, but uses {self.weapon} defensively.")

# Creating objects
ironman = IronMan("Mark 85", 100, "Repulsors")
rescue = Rescue("Rescue Armor", 85, "Mini Cannons", ["Shield Generator", "Grappling Hook"])

# Testing the methods
ironman.display_info()
ironman.attack()

print("-----")

rescue.display_info()
rescue.attack()
