import abc

class GameUnits(abc):
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def get_type(self):
        return self.__class__.__name__

class BattleUnits(GameUnits):
    def __init__(self, name, health, damage):
        super().__init__(name)
        self.health = health
        self.damage = damage

    @abc.abstractmethod
    def attack(self, target):
        pass

    @abc.abstractmethod
    def take_damage(self, amount):
        pass

    def is_alive(self):
        return self.health <= 0

class Npc(abc):
    pass

class Enemy(BattleUnits):
    def __init__(self, name, health=50, damage=10):
        super().__init__(name, health, damage)
        self.enemy_name = name
        print(f"{self.get_type()} with name {self.name} was born on this world.")

    def attack(self, target):
        target.take_damage(self.damage)
        print(f"{self.enemy_name} attack for {self.damage} damage.")

    def take_damage(self, amount):
        self.health -= amount
        print(f"{self.enemy_name} now has {self.health} damage")

class Goblin(BattleUnits):
    pass

class Dragon(BattleUnits):
    def __init__(self, enemy_name, health=100, damage=25, fire_damage=20):
        super().__init__(enemy_name, health, damage)
        self.fire_damage = fire_damage

    def attack(self, target):
        target.take_damage(self.damage)
        print(f"{self.enemy_name} attack for {self.damage} damage.")
        target.take_fire_damage(self.fire_damage)
        print(f"{self.enemy_name} fire attack for {self.fire_damage} damage.")

class Hero(BattleUnits):
    def attack(self, target):
        target.take_damage(self.damage)
        print(f"Hero {self.name} attack {target.get_name()} for {self.damage} damage.")

    def take_damage(self, amount):
        self.health -= amount
        self.show_health()

    def take_fire_damage(self, amount):
        self.health -= amount * 2
        self.show_health()

    def show_health(self):
        print(f"A hero with name {self.name} now take has {self.health} health")
