__all__=[
    "HeroFactory",
    "EnemyFactory"
]

import random
import abc
from .game_units import *

class EnemyNamesDTO:
    dragon_names :list
    goblin_names :list
    mage_names :list

class GameFactory(abc.ABC):

    @abc.abstractmethod
    def create(self):
        pass

class HeroFactory(GameFactory):
    def __init__(self, hero_names=None):
        if hero_names is None:
            self.hero_names = ["NoobHero"]
        else:
            self.hero_names = hero_names

    def create(self):
        hero_name = random.choice(self.hero_names)
        return Hero(hero_name, 250, 50)

class EnemyFactory(GameFactory):
    def __init__(self, enemy_names :dict):
        self.dragon_names = enemy_names["dragon_names"]
        self.goblin_names = enemy_names["goblin_names"]
        self.mage_names = enemy_names["mage_names"]

    def create(self, enemy_type):
        match enemy_type:
            case "Dragon":
                return Dragon(
                    random.choice(self.dragon_names),
                    random.randint(60, 80),
                    40,
                    20
                )
            case "Goblin":
                return Goblin(
                    random.choice(self.goblin_names),
                    random.randint(40, 50),
                    25,
                )
            case "Mage":
                return Mage(
                    random.choice(self.mage_names),
                    30,
                    40
                )
