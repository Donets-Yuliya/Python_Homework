"""Модуль классов воинов"""


class Warrior:
    """Класс воинов"""

    def __init__(self, health=50, attack=5):
        self.health = health
        self.attack = attack
        self.count_enemy = 1

    @property
    def is_alive(self):
        """Свойство, проверяющее жив ли воин"""
        return self.health > 0

    def __str__(self):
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

    def attacked(self, damage):
        """Метод получения урона"""

        self.health -= damage

    def hit(self, enemy):
        """Метод нанесения урона сопернику"""

        enemy.attacked(self.attack)


class Elf(Warrior):
    """Класс эльфов с ХП, атакой и уклонением"""

    def __init__(self, health=45, attack=7, agility=3):
        super().__init__(health, attack)
        self.agility = agility
        self.hits_taken = 0

    def __str__(self):
        """Информация об атрибутах класса"""

        return super().__str__() + f", Agility: {self.agility}"

    def attacked(self, damage):
        """Метод получения урона"""

        self.hits_taken += 1

        if self.hits_taken % (self.agility + 1) != 0:
            super().attacked(damage)


class Orc(Warrior):
    """Класс орков с ХП, атакой и доп.уроном"""

    def __init__(self, health=55, attack=6, fury=2):
        super().__init__(health, attack)
        self.fury = fury
        self.attack_count = 0

    def __str__(self):
        """Информация об атрибутах класса"""

        return super().__str__() + f", Fury: {self.fury}"

    def hit(self, enemy):
        """Метод нанесения урона сопернику"""

        self.attack_count += 1

        if self.attack_count % 3 == 0:
            enemy.attacked(self.attack + self.fury)
        else:
            enemy.attacked(self.attack)


class Dragon(Warrior):
    """Класс драконов с ХП, атакой и уроном огню"""

    def __init__(self, health=100, attack=10, fire_damage=4):
        super().__init__(health, attack)
        self.fire_damage = fire_damage
        self.count_enemy = 2

    def __str__(self):
        """Информация об атрибутах класса"""

        return super().__str__() + f", Fire_damage: {self.fire_damage}"

    def hit(self, enemy, next_enemy=None):
        """Метод нанесения урона сопернику"""

        enemy.attacked(self.attack + self.fire_damage)
        if next_enemy is not None and next_enemy.is_alive:
            next_enemy.attacked(self.fire_damage)


class Hobbit(Warrior):
    """Класс хоббитов с ХП, атакой и двойной атакой"""

    def __init__(self, health=35, attack=3, stealth=4):
        super().__init__(health, attack)
        self.stealth = stealth
        self.attack_count = 0

    def __str__(self):
        """Информация об атрибутах класса"""

        return super().__str__() + f", Stealth: {self.stealth}"

    def hit(self, enemy):
        """Метод нанесения урона сопернику"""

        self.attack_count += 1

        if self.attack_count % self.stealth == 0:
            enemy.attacked(self.attack * 2)
        else:
            enemy.attacked(self.attack)


class Dwarf(Warrior):
    """Класс гномов с ХП, атакой и защитой"""

    def __init__(self, health=60, attack=4, defense=3):
        super().__init__(health, attack)
        self.defense = defense

    def __str__(self):
        """Информация об атрибутах класса"""

        return super().__str__() + f", Defense: {self.defense}"

    def attacked(self, damage):
        """Метод получения урона"""

        super().attacked(max(damage - self.defense, 0))


class Army:
    """Класс армии воинов"""

    def __init__(self):
        self.members = []

    @property
    def start_index(self):
        """Индекс первого живого воина в армии"""

        for ind, el in enumerate(self.members):
            if el.is_alive:
                return ind
        return None

    @property
    def second_index(self):
        """Индекс второго живого воина в армии"""

        first_ind = self.start_index

        if first_ind is not None:
            for ind, el in enumerate(self.members[first_ind + 1:],
                                     start=first_ind + 1):
                if el.is_alive:
                    return ind
        return None

    @property
    def is_alive(self):
        """Свойство, проверяющее есть ли живые воины в армии"""

        return bool([el for el in self.members if el.is_alive])

    @property
    def alive_count(self):
        """Количество живых воинов"""

        return sum(1 for el in self.members if el.is_alive)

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

    def __str__(self):
        """Информация о всех воинах в армии"""

        return "\n".join([str(el) for el in self.members])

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

    def hit(self, enemy_army):
        """Метод нанесения урона армии соперника"""

        start = self.start_index
        start_enemy = enemy_army.start_index
        second_enemy = enemy_army.second_index

        if self.members[start].count_enemy == 2 and second_enemy is not None:
            self.members[start].hit(enemy_army.members[start_enemy],
                                    enemy_army.members[second_enemy])
        else:
            self.members[start].hit(enemy_army.members[start_enemy])


class Battle:
    """Класс для проведения битвы между армиями"""

    @classmethod
    def fight(cls, army1, army2):
        """Битва между армиями"""

        is_first = True

        while army1.is_alive and army2.is_alive:

            if is_first:

                count1_start = army1.alive_count
                count2_start = army2.alive_count

                while (count1_start == army1.alive_count
                       and count2_start == army2.alive_count):
                    army1.hit(army2)
                    if count2_start == army2.alive_count:
                        army2.hit(army1)

                if count2_start != army2.alive_count:
                    is_first = False

            else:
                count1_start = army1.alive_count
                count2_start = army2.alive_count

                while (count1_start == army1.alive_count
                        and count2_start == army2.alive_count):
                    army2.hit(army1)
                    if count1_start == army1.alive_count:
                        army1.hit(army2)

                if count1_start != army1.alive_count:
                    is_first = True

        return army1.is_alive
