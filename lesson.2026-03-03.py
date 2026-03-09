class Enemy:
    def __init__(self, enemy_name, health=50, damage=5):
        self.enemy_name = enemy_name
        self.damage = damage
        self.health = health

    def get_name(self):
        return self.enemy_name

    def attack(self, target):
        target.take_damage(self.damage)
        print(f"{self.enemy_name} attack for {self.damage} damage.")

    def take_damage(self, amount):
        self.health -= amount
        print(f"{self.enemy_name} now has {self.health} damage")

    def is_alive(self):
        return self.health > 0

class Goblin(Enemy):
    pass

class Dragon(Enemy):
    def __init__(self, enemy_name, health=100, damage=25, fire_damage=20):
        super().__init__(enemy_name, health, damage)
        self.fire_damage = fire_damage

    def attack(self, target):
        target.take_damage(self.damage)
        print(f"{self.enemy_name} attack for {self.damage} damage.")
        target.take_fire_damage(self.fire_damage)
        print(f"{self.enemy_name} fire attack for {self.fire_damage} damage.")

class Hero:
    def __init__(self, name="Hero", health=100, damage=40):
        self.damage = damage
        self.name = name
        self.health = health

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

    def is_alive(self):
        return self.health > 0


hero = Hero("Student", 300)
enemy1 = Goblin("Tigran", 50)
enemy2 = Dragon("FireBall", 150)

enemy1.attack(hero)
enemy2.attack(hero)

hero.attack(enemy1)

#if enemy1.is_alive(): print(f"Enemy die.")
#else: print(f"Enemy alive")
