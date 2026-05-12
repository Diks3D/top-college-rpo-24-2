__all__ = [
    "Hero",
    "Dragon",
    "Goblin",
    "Mage",
]

import abc
import enum

class UnitsDamage(enum.StrEnum):
    physical = "physical"
    magical = "magical"

class GameUnits(abc.ABC):
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def get_type(self):
        return self.__class__.__name__

class BattleUnits(abc.ABC):
    def __init__(self, health, damage):
        self.health = health
        self.damage = damage

    @abc.abstractmethod
    def attack(self, target):
        pass

    @abc.abstractmethod
    def take_damage(self, amount, damage_type):
        pass

    def is_not_alive(self):
        return self.health <= 0

#class Npc(abc):
#   pass

class Enemy(GameUnits, BattleUnits):
    def __init__(self, name, health=50, damage=10):
        GameUnits.__init__(self, name)
        BattleUnits.__init__(self, health, damage)
        print(f"{self.get_type()} with name {self.name} was born on this world.")

    def attack(self, target):
        target.take_damage(self.damage, UnitsDamage.physical)
        print(f"{self.get_type()} with name {self.get_name()} attack for {self.damage} damage.")

    def take_damage(self, amount, damage_type=UnitsDamage.physical):
        if damage_type == UnitsDamage.magical:
            self.health -= amount * 1.5
        elif damage_type == UnitsDamage.physical:
            self.health -= amount
        else:
            raise ValueError(f"Damage type {damage_type} not founs in enum UnitsDamage")

        if self.is_not_alive():
            self.health = 0
        print(f"{self.get_type()} with name {self.get_name()} now has {self.health} damage")

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}', '{self.health}', '{self.damage}')"

class Goblin(Enemy):
    pass

class Mage(Enemy):
    def attack(self, target):
        target.take_damage(self.damage, 'magical')
        print(f"{self.get_type()} with name {self.get_name()} attack for {self.damage} damage.")

class Dragon(Enemy):
    def __init__(self, name, health=100, damage=25, fire_damage=20):
        super().__init__(name, health, damage)
        self.fire_damage = fire_damage

    def attack(self, target):
        target.take_damage(self.damage, UnitsDamage.physical)
        print(f"{self.get_type()} with name {self.get_name()} attack for {self.damage} damage.")
        target.take_damage(self.damage, UnitsDamage.magical)
        print(f"{self.get_type()} with name {self.get_name()} fire attack for {self.fire_damage} damage.")

    def __repr__(self):
        return f"Dragon('{self.name}', '{self.health}', '{self.damage}', '{self.fire_damage}')"

class Hero(GameUnits, BattleUnits):
    def __init__(self, name, health=50, damage=10):
        GameUnits.__init__(self, name)
        BattleUnits.__init__(self, health, damage)
        print(f"Hero {self.name} was born on this world.")

    def attack(self, target):
        target.take_damage(self.damage, UnitsDamage.physical)
        print(f"Hero {self.name} attack {target.get_name()} for {self.damage} damage.")

    def take_damage(self, amount, damage_type=UnitsDamage.physical):
        if damage_type == UnitsDamage.magical:
            self.health -= amount * 1.5
        elif damage_type == UnitsDamage.physical:
            self.health -= amount
        else:
            raise ValueError(f"Damage type {damage_type} not founs in enum UnitsDamage")

        if self.is_not_alive():
            self.health = 0

    def __repr__(self):
        return f"Hero('{self.name}', '{self.health}', '{self.damage}')"