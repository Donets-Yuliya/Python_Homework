"""Модуль с функциями драки между существами"""


def attack(round_num, war1, war2, type_return=None):
    """Функция одной атаки между воинами.
    Возвращает воинов и статистику атаки"""

    stat = {"round": round_num,
            "attack": war1.__class__.__name__,
            "damage": 0,
            "warrior1 HP": war1.health,
            "warrior2 HP": war2.health,
            "inform": None}

    damage = war1.attack  # базовая атака
    inform = ''

    # бафы атаки первого воина
    if hasattr(war1, "fury") and round_num % 3 == 0:
        damage += war1.fury
        inform = stat["attack"] + " атакует с яростью"

    if hasattr(war1, "fire_damage"):
        damage += war1.fire_damage
        st = f"{stat["attack"]} атакует с огнем"
        inform = ", ".join(filter(None, [inform, st]))

    if hasattr(war1, "stealth") and round_num % war1.stealth == 0:
        damage *= 2
        st = f"{stat["attack"]} использует двойную атаку"
        inform = ", ".join(filter(None, [inform, st]))

    # дебафы атаки (защита) второго воина
    if hasattr(war2, "agility") and round_num % (war2.agility + 1) == 0:
        damage = 0
        st = f"{war2.__class__.__name__} уклоняется"
        inform = ", ".join(filter(None, [inform, st]))

    if hasattr(war2, "defense"):
        damage = max(0, damage - war2.defense)
        st = f"{war2.__class__.__name__} защищается"
        inform = ", ".join(filter(None, [inform, st]))

    stat["damage"] = damage
    stat["inform"] = inform
    war2.health -= damage
    stat["warrior2 HP"] = war2.health

    if type_return == "statistics":
        return war1, war2, stat
    return war1, war2


def attack_3(round_num, war1, war2, war3, type_return=None):
    """Функция одной атаки между тремя воинами.
    Возвращает воинов и статистику атаки"""
    # Нужна для драконов

    stat = {"round": round_num,
            "attack": war1.__class__.__name__,
            "damage": 0,
            "warrior1 HP": war1.health,
            "warrior2 HP": war2.health,
            "warrior3 HP": war3.health,
            "inform": None}

    war1, war2, stat_attack = attack(round_num, war1, war2, "statistics")
    stat.update(stat_attack)

    if hasattr(war1, "fire_damage"):
        war3.health -= war1.fire_damage
        stat["warrior3 HP"] = war3.health

    if type_return == "statistics":
        return war1, war2, war3, stat
    return war1, war2, war3


def fight_statistics(warrior1, warrior2):
    """Функция статистики боя между двумя воинами"""

    round_num = 0

    lst_attack = []

    while warrior1.is_alive and warrior2.is_alive:
        round_num += 1

        warrior1, warrior2, stat_attack = attack(round_num,
                                                 warrior1,
                                                 warrior2,
                                                 "statistics")
        lst_attack.append(stat_attack)

        if warrior2.is_alive:
            warrior2, warrior1, stat_attack = attack(round_num,
                                                     warrior2,
                                                     warrior1,
                                                     "statistics")
            lst_attack.append(stat_attack)

    return lst_attack


def fight_one_by_one(warrior1, warrior2):
    """Функция для битвы между двумя воинами"""

    round_num = 0

    while warrior1.is_alive and warrior2.is_alive:
        round_num += 1
        warrior1, warrior2 = attack(round_num, warrior1, warrior2)

        if warrior2.is_alive:
            warrior2, warrior1 = attack(round_num, warrior2, warrior1)

    return warrior1.is_alive
