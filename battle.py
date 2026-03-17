from game.game_units import Hero
from game.game_units import Goblin
from game.game_units import Dragon

hero = Hero("Student", 300)
enemy1 = Goblin("Tigran", 50)
enemy2 = Dragon("FireBall", 150)

enemy1.attack(hero)
enemy2.attack(hero)

hero.attack(enemy1)