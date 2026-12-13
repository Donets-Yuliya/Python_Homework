"""Модуль основной программы"""

import warriors as war
import fighting as f

boris = war.Elf()
print(boris.info())
boris = boris*2
boris = 5+boris
print(boris.info())

boris = war.Elf()
emelya = war.Orc()

boris.info()
emelya.info()

print(*f.fight_statistics(boris, emelya), sep="\n")
print()
print(f.fight_one_by_one(boris, emelya))

boris = war.Dragon()
emelya = war.Hobbit()

print(boris.info())
print(emelya.info())

print(*f.fight_statistics(emelya, boris), sep="\n")
print()
print(f.fight_one_by_one(boris, emelya))

a1 = war.Army()

a1.add_members("Dragon", 2)

print(*a1.info(), sep="\n")
print()

a2 = war.Army()
a2.add_members("Orc", 4)
a2.add_members("Hobbit", 2)

print(*a2.info(), sep="\n")
print()

print(war.Battle().fight(a1, a2))

print(*a1.info(), sep="\n")
print('A1 off')

print(*a2.info(), sep="\n")
print('A2 off')

a1 = 2*a1
a1 = a1+2

print(*a1.info(), sep="\n")
