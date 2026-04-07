__all__ = [
    "Game"
]

import random
from .service_container import ServiceContainer

class Game():
    def __init__(self, config=None):
        self.hero_factory = ServiceContainer.get_service('hero_factory')
        self.enemy_factory = ServiceContainer.get_service('enemy_factory')
        self.hero = None
        self.enemies = []
        if config is None:
            self.config = {}
        else:
            self.config=config

    def load_game(self):
        if self.hero is None:
            self.hero = self.hero_factory.create()

        if len(self.enemies) == 0:
            for enemy_class in random.choices(self.config.get("enemy_types"), weights=self.config.get("enemy_born_chances"), k=4):
                self.enemies.append(self.enemy_factory.create(enemy_class))

    def create_hero(self):
        pass

    def load_hero(self):
        pass

    def save_hero(self):
        pass

    def battle(self):
        for i in range(0, len(self.enemies) - 1):  # Каждый цикл - Раунд
            random.shuffle(self.enemies)
            for index, enemy in enumerate(self.enemies):
                enemy.attack(self.hero)
                if self.hero.is_not_alive():
                    print("Game Over")
                    exit(0)
                self.hero.attack(enemy)
                if enemy.is_not_alive():
                    self.enemies.pop(index)

        print(f"Hero with name {self.hero.name} win with {self.hero.health} HP")