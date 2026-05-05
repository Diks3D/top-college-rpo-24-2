__all__ = [
    "Game"
]

import random
import json
from settings import *
from .factories import *
from .service_container import ServiceContainer

class Game():
    def __init__(self):
        self.hero = None
        self.enemies = []
        hero_names = []
        with open(ROOT_DIR / base.HERO_NAMES_FILE_PATH, "r") as file:
            for line in file:
                hero_names.append(line.strip().strip('"'))

        enemy_names = []
        with open(ROOT_DIR / base.ENEMY_NAMES_FILE_PATH, "r") as file:
            enemy_names = json.load(file)

        hero_factory = HeroFactory(hero_names)
        enemy_factory = EnemyFactory(enemy_names)
        ServiceContainer.set_service('hero_factory', hero_factory)
        ServiceContainer.set_service('enemy_factory', enemy_factory)

    def load_game(self):
        if self.hero is None:
            hero_factory = ServiceContainer.get_service('hero_factory')
            self.hero = hero_factory.create()

        if len(self.enemies) == 0:
            enemy_factory = ServiceContainer.get_service('enemy_factory')
            for enemy_class in random.choices(base.ENEMY_CLASSES, weights=base.BORN_CHANCES, k=4):
                self.enemies.append(enemy_factory.create(enemy_class))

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