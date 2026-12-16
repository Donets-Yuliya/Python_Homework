"""Модуль с функциями драки между существами"""


def fight(warrior1, warrior2):
    """Функция атаки между двумя воинами"""

    while warrior1.is_alive and warrior2.is_alive:
        warrior1.hit(warrior2)

        if warrior2.is_alive:
            warrior2.hit(warrior1)

    return warrior1.is_alive


def fight_statistics(warrior1, warrior2):
    """Функция статистики атаки между двумя воинами"""

    lst_stat = []
    round_num = 0

    while warrior1.is_alive and warrior2.is_alive:
        round_num += 1
        health_start = warrior2.health

        warrior1.hit(warrior2)

        stat = {"round": round_num,
                "attack": warrior1.__class__.__name__,
                "damage": health_start - warrior2.health,
                "warrior1 HP": warrior1.health,
                "warrior2 HP": warrior2.health}

        lst_stat.append(stat)

        if warrior2.is_alive:

            health_start = warrior1.health
            warrior2.hit(warrior1)

            stat = {"round": round_num,
                    "attack": warrior2.__class__.__name__,
                    "damage": health_start - warrior1.health,
                    "warrior1 HP": warrior1.health,
                    "warrior2 HP": warrior2.health}
            lst_stat.append(stat)

    return lst_stat
