
import json


class Pokemon:
    def __init__(self, id, nama, level, hp, attack, defense, speed):
        self.idPokemon = id
        self.nama = nama
        self.level = level
        self.hp = hp
        self.maxHp = hp
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.exp = 0

    def info_pokemon(self):
        print("==========================")
        print("ID       :", self.idPokemon)
        print("Nama     :", self.nama)
        print("Level    :", self.level)
        print("HP       :", self.hp, "/", self.maxHp)
        print("Attack   :", self.attack)
        print("Defense  :", self.defense)
        print("Speed    :", self.speed)
        print("EXP      :", self.exp)
        print("==========================")


def loadPokemon():
    with open("data/pokemon.json", "r") as file:
        data = json.load(file)

    daftarPokemon = []

    for p in data:
        pokemon = Pokemon(
            p["id"],
            p["nama"],
            p["level"],
            p["hp"],
            p["attack"],
            p["defense"],
            p["speed"]
        )

        daftarPokemon.append(pokemon)

    return daftarPokemon


def cariPokemon(daftarPokemon, id):
    for pokemon in daftarPokemon:
        if pokemon.idPokemon == id:
            return pokemon

    return None
