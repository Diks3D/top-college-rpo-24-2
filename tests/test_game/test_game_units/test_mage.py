
import pytest

from game.game_units import GameUnits, BattleUnits

class TestMage():

    def test_is_mage_class_has_super(self, a_mage):
        assert isinstance(a_mage, (GameUnits, BattleUnits))

    @pytest.mark.parametrize("method_name", [
        'get_name',
        'get_type',
        'attack',
        'take_damage',
        'is_not_alive'
    ])
    def test_mage_has_method(self, method_name, a_mage):
        assert hasattr(a_mage, method_name)

    def test_mage_get_type(self, a_mage):
        assert a_mage.get_type() == "Mage"

    def test_mage_get_name(self, a_mage):
        assert a_mage.get_name() == "MegaVolt"

    def test_mage_take_physical_damage(self, a_mage):
        a_mage.take_damage(30, 'physical')
        assert a_mage.health == 20

    def test_mage_take_magical_damage(self, a_mage):
        a_mage.take_damage(10, 'magical')
        assert a_mage.health == 35

    @pytest.mark.parametrize("damage,alive_state,has_hp_now", [
        (45, False, 5),
        (50, True, 0),
        (55, True, 0),
    ])
    def test_mage_alive_after_damage(self, damage, alive_state, has_hp_now, a_mage):
        a_mage.take_damage(damage, 'physical')
        assert a_mage.is_not_alive() == alive_state
        assert a_mage.health == has_hp_now

    def test_mage_attack(self):
        pass