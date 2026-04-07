import pytest

from game.game_units import GameUnits, BattleUnits

class TestDragon():

    def test_is_dragon_class_has_super(self, a_dragon):
        assert isinstance(a_dragon, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_type',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_dragon_has_method(self, method_name, a_dragon):
        assert hasattr(a_dragon, method_name)

    def test_dragon_get_type(self, a_dragon):
        assert a_dragon.get_type() == "Dragon"

    def test_dragon_get_name(self, a_dragon):
        assert a_dragon.get_name() == "FireWall"

    def test_dragon_take_physical_damage(self, a_dragon):
        a_dragon.take_damage(50, 'physical')
        assert a_dragon.health == 50

    def test_dragon_take_magical_damage(self, a_dragon):
        a_dragon.take_damage(30, 'magical')
        assert a_dragon.health == 55

    @pytest.mark.parametrize("damage,alive_state,has_hp_now", [
        (50, False, 50),
        (100, True, 0),
        (150, True, 0),
    ])
    def test_dragon_alive_after_damage(self, damage, alive_state, has_hp_now, a_dragon):
        a_dragon.take_damage(damage, 'physical')
        assert a_dragon.is_not_alive() == alive_state
        assert a_dragon.health == has_hp_now

    def test_dragon_attack(self):
        pass