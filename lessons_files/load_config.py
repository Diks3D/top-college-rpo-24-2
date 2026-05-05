import configparser
import os
import json
from pathlib import Path

ROOT_DIR = os.path.dirname(os.path.abspath(f"{__file__}/.."))
# print(__file__)
# print(f"{__file__}/..")
# print(os.path.abspath(f"{__file__}/.."))
print(ROOT_DIR)

config = configparser.ConfigParser()
print("{root}/settings/config.ini".format(root=ROOT_DIR))
config.read(r"{root}/settings/config.ini".format(root=ROOT_DIR))

print(config.sections())
print(config["develop"]["BornChance"])
print(config["develop"]["EnemyClasses"])
print(config["test"]["BornChance"])
print(config["test"]["EnemyClasses"])

debug = bool(config["develop"]["Debug"])
print(debug)
# if debug is True:
#     print(f"{debug} True")
# else:
#     print(f"{debug} False")

hero_filename = r"{root}/resource/hero_names.txt".format(root=ROOT_DIR)
print(hero_filename)
hero_filename = ROOT_DIR + os.path.sep + os.path.sep.join("resource/hero_names.txt".split('/'))
print(hero_filename)

def get_full_path(local_path):
    return ROOT_DIR + os.path.sep + os.path.sep.join(local_path.split('/'))

os.path.isfile(hero_filename)
hero_names = []
file1 = open(hero_filename, 'r') #r, a, w, +, b
print(file1.readlines())
file1.close()

file1 = open(hero_filename, 'r') #r, a, w, +, b
for line in file1:
    hero_names.append(line.strip().strip('"'))
file1.close()
print(hero_names)

enemy_names_file_path = get_full_path("resource/enemy_names.json")
with open(enemy_names_file_path, "r") as file3:
    enemy_names = json.load(file3)

print(enemy_names)

print(Path(__file__))
print(Path(__file__).parent)
print(Path(__file__).parent.parent)
print(Path(Path.cwd()).parent)



