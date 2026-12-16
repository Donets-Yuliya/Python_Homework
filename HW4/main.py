"""Модуль основной программы"""

import warriors as war
import fighting as f

boris = war.Elf()
print(str(boris))
boris = boris*2
boris = 5+boris
print(str(boris))

boris = war.Elf()
emelya = war.Orc()

print(str(boris))
print(str(emelya))

print(*f.fight_statistics(boris, emelya), sep="\n")
print()
print(f.fight(boris, emelya))

boris = war.Hobbit()
emelya = war.Dwarf()

print(str(boris))
print(str(emelya))

print(*f.fight_statistics(boris, emelya), sep="\n")
print()
print(f.fight(boris, emelya))

boris = war.Dragon()
emelya = war.Hobbit()

print(str(boris))
print(str(emelya))

print(*f.fight_statistics(emelya, boris), sep="\n")
print()
print(f.fight(boris, emelya))

a1 = war.Army()

a1.add_members("Dragon", 2)

print(str(a1))
print()

a2 = war.Army()
a2.add_members("Orc", 4)
a2.add_members("Hobbit", 2)

print(str(a2))
print()

print(war.Battle().fight(a1, a2))

print(str(a1))
print('A1 off')

print(str(a2))
print('A2 off')

a1 = 2*a1
a1 = a1+2

print(str(a1))
