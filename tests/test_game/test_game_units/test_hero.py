import pytest

from game.game_units import GameUnits, BattleUnits

class TestHero():

    def test_is_hero_class_has_super(self, a_hero):
        assert isinstance(a_hero, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_type',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_hero_has_method(self, method_name, a_hero):
        assert hasattr(a_hero, method_name)

    def test_hero_get_type(self, a_hero):
        assert a_hero.get_type() == "Hero"

    def test_hero_get_name(self, a_hero):
        assert a_hero.get_name() == "Student"

    def test_hero_take_physical_damage(self, a_hero):
        a_hero.take_damage(50, 'physical')
        assert a_hero.health == 100

    def test_hero_take_magical_damage(self, a_hero):
        a_hero.take_damage(30, 'magical')
        assert a_hero.health == 105

    @pytest.mark.parametrize("damage,alive_state,has_hp_now", [
        (100, False, 50),
        (150, True, 0),
        (200, True, 0),
    ])
    def test_hero_alive_after_damage(self, damage, alive_state, has_hp_now, a_hero):
        a_hero.take_damage(damage, 'physical')
        assert a_hero.is_not_alive() == alive_state
        assert a_hero.health == has_hp_now

    def test_hero_attack(self):
        pass