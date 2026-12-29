
from pokemon import loadPokemon
from queue import Queue
from evolution import EvolutionTree


# =====================================
# LOAD DATA
# =====================================

daftarPokemon = loadPokemon()

evolution = EvolutionTree()
evolution.loadEvolution()


# =====================================
# PILIH POKEMON
# =====================================

def tampilkanPokemon():
    print("\n========== DAFTAR POKEMON ==========")

    for pokemon in daftarPokemon:
        print(
            pokemon.idPokemon,
            ".",
            pokemon.nama,
            "| Level:",
            pokemon.level,
            "| HP:",
            pokemon.hp
        )


def pilihPokemon():
    tampilkanPokemon()

    try:
        pilihan = int(input("\nMasukkan ID Pokemon: "))

        for pokemon in daftarPokemon:
            if pokemon.idPokemon == pilihan:
                return pokemon

        print("Pokemon tidak ditemukan!")

    except ValueError:
        print("Masukkan angka yang valid!")

    return None


# =====================================
# SISTEM DAMAGE
# =====================================

def hitungDamage(attacker, defender):
    damage = attacker.attack - (defender.defense // 2)

    if damage < 1:
        damage = 1

    return damage


def serang(attacker, defender):
    damage = hitungDamage(attacker, defender)

    defender.hp -= damage

    if defender.hp < 0:
        defender.hp = 0

    print("\n", attacker.nama, "menyerang!")
    print("Damage:", damage)
    print(
        defender.nama,
        "HP tersisa:",
        defender.hp,
        "/",
        defender.maxHp
    )


# =====================================
# STATUS BATTLE
# =====================================

def tampilkanStatus(player, enemy):
    print("\n========== BATTLE STATUS ==========")

    print(
        player.nama,
        "| HP:",
        player.hp,
        "/",
        player.maxHp
    )

    print(
        enemy.nama,
        "| HP:",
        enemy.hp,
        "/",
        enemy.maxHp
    )

    print("===================================")


# =====================================
# SISTEM BATTLE
# =====================================

def mulaiBattle(player, enemy):

    if player == enemy:
        print("Tidak bisa melawan Pokemon sendiri!")
        return

    if player.hp <= 0 or enemy.hp <= 0:
        print("Pokemon harus memiliki HP lebih dari 0!")
        return

    print("\n========== POKEMON BATTLE ==========")
    print(player.nama, "VS", enemy.nama)

    while player.hp > 0 and enemy.hp > 0:

        turnQueue = Queue()

        # Mengatur urutan berdasarkan speed
        if player.speed >= enemy.speed:
            turnQueue.enqueue(player)
            turnQueue.enqueue(enemy)
        else:
            turnQueue.enqueue(enemy)
            turnQueue.enqueue(player)

        tampilkanStatus(player, enemy)

        print("\nUrutan giliran:")
        turnQueue.tampilkanQueue()

        while not turnQueue.isEmpty():

            attacker = turnQueue.dequeue()

            if player.hp <= 0 or enemy.hp <= 0:
                break

            if attacker == player:
                serang(player, enemy)
            else:
                serang(enemy, player)

    print("\n========== HASIL BATTLE ==========")

    if player.hp > 0:
        print("YOU WIN!")
        print(player.nama, "berhasil mengalahkan", enemy.nama)

        player.exp += 50

        print("EXP bertambah 50!")

        if player.exp >= 100:
            player.level += 1
            player.exp -= 100

            player.maxHp += 10
            player.attack += 5
            player.defense += 3

            player.hp = player.maxHp

            print("\nLEVEL UP!")
            print("Level sekarang:", player.level)

    else:
        print("YOU LOSE!")
        print(enemy.nama, "memenangkan battle!")

    # Pemulihan HP setelah battle
    player.hp = player.maxHp
    enemy.hp = enemy.maxHp


# =====================================
# MENU EVOLUTION
# =====================================

def menuEvolution():
    print("\n========== EVOLUTION TREE ==========")

    evolution.tampilkanEvolution()

    nama = input("\nCari jalur evolusi Pokemon: ")

    evolution.tampilkanJalur(nama)


# =====================================
# MENU UTAMA
# =====================================

def menuUtama():

    while True:

        print("\n========== POKEMON GAME ==========")
        print("1. Lihat Daftar Pokemon")
        print("2. Lihat Status Pokemon")
        print("3. Pokemon Battle")
        print("4. Evolution Tree")
        print("0. Exit")
        print("==================================")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkanPokemon()

        elif pilihan == "2":
            pokemon = pilihPokemon()

            if pokemon is not None:
                pokemon.info_pokemon()

        elif pilihan == "3":
            print("\nPilih Pokemon Player")
            player = pilihPokemon()

            if player is None:
                continue

            print("\nPilih Pokemon Enemy")
            enemy = pilihPokemon()

            if enemy is None:
                continue

            mulaiBattle(player, enemy)

        elif pilihan == "4":
            menuEvolution()

        elif pilihan == "0":
            print("\nTerima kasih sudah bermain!")
            break

        else:
            print("Pilihan tidak valid!")


# =====================================
# RUN PROGRAM
# =====================================

menuUtama()
