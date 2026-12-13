"""Модуль классов воинов"""

import fighting as f


class Warrior:
    """Класс воинов"""

    def __init__(self, health=50, attack=5):
        self.health = health
        self.attack = attack

    @property
    def is_alive(self):
        """Свойство, проверяющее жив ли воин"""
        return self.health > 0

    def info(self):
        """Информация об атрибутах класса"""

        c_name = self.__class__.__name__
        return f"Type: {c_name}, Health: {self.health}, Attack: {self.attack}"

    def __add__(self, other):
        self.health += other
        self.attack += other
        return self

    def __radd__(self, other):
        return self.__add__(other)

    def __iadd__(self, other):
        return self.__add__(other)

    def __mul__(self, other):
        self.health *= other
        self.attack *= other
        return self

    def __rmul__(self, other):
        return self.__mul__(other)

    def __imul__(self, other):
        return self.__mul__(other)


class Elf(Warrior):
    """Класс эльфов с ХП, атакой и уклонением"""

    def __init__(self, health=45, attack=7, agility=3):
        super().__init__(health, attack)
        self.agility = agility

    def info(self):
        """Информация об атрибутах класса"""

        return super().info() + f", Agility: {self.agility}"


class Orc(Warrior):
    """Класс орков с ХП, атакой и доп.уроном"""

    def __init__(self, health=55, attack=6, fury=2):
        super().__init__(health, attack)
        self.fury = fury

    def info(self):
        """Информация об атрибутах класса"""

        return super().info() + f", Fury: {self.fury}"


class Dragon(Warrior):
    """Класс драконов с ХП, атакой и уроном огню"""

    def __init__(self, health=100, attack=10, fire_damage=4):
        super().__init__(health, attack)
        self.fire_damage = fire_damage

    def info(self):
        """Информация об атрибутах класса"""

        return super().info() + f", Fire_damage: {self.fire_damage}"


class Hobbit(Warrior):
    """Класс хоббитов с ХП, атакой и двойной атакой"""

    def __init__(self, health=35, attack=3, stealth=4):
        super().__init__(health, attack)
        self.stealth = stealth

    def info(self):
        """Информация об атрибутах класса"""

        return super().info() + f", Stealth: {self.stealth}"


class Dwarf(Warrior):
    """Класс гномов с ХП, атакой и защитой"""

    def __init__(self, health=60, attack=4, defense=3):
        super().__init__(health, attack)
        self.defense = defense

    def info(self):
        """Информация об атрибутах класса"""

        return super().info() + f", Defense: {self.defense}"


class Army:
    """Класс армии воинов"""

    def __init__(self):
        self.members = []

    @property
    def is_alive(self):
        """Свойство, проверяющее есть ли живие воины в армии"""
        return bool([el for el in self.members if el.is_alive])

    def add_members(self, warrior_type, count):
        """Добавить воинов в армию"""

        match warrior_type:
            case "Elf":
                for _ in range(count):
                    self.members.append(Elf())
            case "Orc":
                for _ in range(count):
                    self.members.append(Orc())
            case "Dragon":
                for _ in range(count):
                    self.members.append(Dragon())
            case "Hobbit":
                for _ in range(count):
                    self.members.append(Hobbit())
            case "Dwarf":
                for _ in range(count):
                    self.members.append(Dwarf())
            case "Warrior":
                for _ in range(count):
                    self.members.append(Warrior())

    def del_members(self, warrior_type):
        """Удалить воинов из армии"""

        war = ''

        match warrior_type:
            case "Elf":
                war = Elf()
            case "Orc":
                war = Orc()
            case "Dragon":
                war = Dragon()
            case "Hobbit":
                war = Hobbit()
            case "Dwarf":
                war = Dwarf()
            case "Warrior":
                war = Warrior()

        if war != '':
            self.members = [el for el in self.members
                            if type(el) is not type(war)]

    def info(self):
        """Информация о всех воинах в армии"""

        return [el.info() for el in self.members]

    def __add__(self, other):
        for i, _ in enumerate(self.members):
            self.members[i].attack += other
        return self

    def __radd__(self, other):
        return self.__add__(other)

    def __iadd__(self, other):
        return self.__add__(other)

    def __mul__(self, other):
        for i, _ in enumerate(self.members):
            self.members[i].attack *= other
        return self

    def __rmul__(self, other):
        return self.__mul__(other)

    def __imul__(self, other):
        return self.__mul__(other)


class Battle:
    """Класс для проведения битвы между армиями"""

    @classmethod
    def fight_start_army(cls, army1, army2):
        """Функция битвы между одним/двумя воинами двух армиями"""
        round_num = 0

        while (army1.members[0].is_alive
                and army2.members[0].is_alive):
            round_num += 1
            if (hasattr(army1.members[0], "fire_damage")
                    and len(army2.members) > 1):
                (army1.members[0],
                 army2.members[0],
                 army2.members[1]) = f.attack_3(round_num,
                                                army1.members[0],
                                                army2.members[0],
                                                army2.members[1])
                if not army2.members[1].is_alive:
                    army2.members.pop(1)
            else:
                (army1.members[0],
                 army2.members[0]) = f.attack(round_num,
                                              army1.members[0],
                                              army2.members[0])

            if army2.members[0].is_alive:
                if (hasattr(army2.members[0], "fire_damage")
                        and len(army1.members) > 1):
                    (army2.members[0],
                     army1.members[0],
                     army1.members[1]) = f.attack_3(round_num,
                                                    army2.members[0],
                                                    army1.members[0],
                                                    army1.members[1])
                    if not army1.members[1].is_alive:
                        army1.members.pop(1)
                else:
                    (army2.members[0],
                     army1.members[0]) = f.attack(round_num,
                                                  army2.members[0],
                                                  army1.members[0])

        return army1, army2

    @classmethod
    def fight(cls, army1, army2):
        """Битва между армиями"""

        is_first = True

        while army1.is_alive and army2.is_alive:

            if is_first:
                army1, army2 = Battle.fight_start_army(army1, army2)
                if army1.members[0].is_alive:
                    army2.members.pop(0)
                    is_first = False
                else:
                    army1.members.pop(0)

            else:
                army2, army1 = Battle.fight_start_army(army2, army1)
                if army2.members[0].is_alive:
                    army1.members.pop(0)
                    is_first = True
                else:
                    army2.members.pop(0)

        return bool(len(army1.members))
