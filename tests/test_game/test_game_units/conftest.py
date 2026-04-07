import pytest

from game.game_units import Hero, Dragon, Mage

@pytest.fixture
def a_hero():
    return Hero("Student", 150, 50)

@pytest.fixture
def a_dragon():
    return Dragon("FireWall", 100, 30, 15)

@pytest.fixture
def a_mage():
    return Mage("MegaVolt", 50, 20)