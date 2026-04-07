from game.factories import *
from game.game import Game
from game.service_container import ServiceContainer

enemies = []
enemy_types = ["Dragon", "Goblin", "Mage"]
enemy_born_chances = [0.2, 0.5, 0.3]
hero_names = ["CastIronButt", "ShortLive", "SteelBalls"]
enemy_names = ["HeroCutter", "FireBall", "BigCudgel", "HollowHead", "ZeroBrain"]

config = {
    "enemy_types": ["Dragon", "Goblin", "Mage"],
    "enemy_born_chances": [0.2, 0.5, 0.3]
}

hero_factory = HeroFactory(hero_names)
enemy_factory = EnemyFactory(enemy_names, enemy_names, enemy_names)
ServiceContainer.set_service('hero_factory', hero_factory)
ServiceContainer.set_service('enemy_factory', enemy_factory)

game = Game(config)
game.load_game()
game.battle()