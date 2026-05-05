__all__ = [
    "ROOT_DIR", "ENV", "LOCALE", "DEBUG",
    "HERO_NAMES_FILE_PATH", "ENEMY_NAMES_FILE_PATH",
    "ENEMY_CLASSES", "BORN_CHANCES"
]

#https://docs.python.org/3/library/configparser.html
import configparser
#https://github.com/HBNetwork/python-decouple
from decouple import config
#https://docs.python.org/3/library/pathlib.html
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent

print(ROOT_DIR)

config_ini = configparser.ConfigParser()
config_ini.read(ROOT_DIR / "settings" / "config.ini")

ENV = config("ENV", default="production")

LOCALE = config("LOCALE", default="en")

DEBUG = config("DEBUG", default=False, cast=bool)

HERO_NAMES_FILE_PATH="resources/hero_names.txt"

ENEMY_NAMES_FILE_PATH="resources/enemy_names.json"

ENEMY_CLASSES = config_ini[ENV]["EnemyClasses"].split(",")

# def convert_to_float(val):
#     return float(val)
#
# BORN_CHANCES = list(map(convert_to_float, config_ini[ENV]["BornChance"].split(",")))
BORN_CHANCES = list(map(lambda val: float(val), config_ini[ENV]["BornChance"].split(",")))