s = {1, 2, 2, 14, 6, 3, 6, 2, 5, 4, 16, 34}
print("Початкова множина: ", s)
print()

s.add(15)
print("Додамо значення 15(add()): ", s)
print()

s.remove(2)
print("Виделення значення 2(remove()): ", s)
print()

s.discard(14)
print("Видалимо значення 14: ", s)
print()

s2 = {1, 2, 6, 7, 4, 45, 3, 2}
print("Друга множина: ", s2)
print()

s_s2 = s.union(s2)
print("Об'єднання двох множин(union()): ", s_s2)
print()

s_s2inter = s.intersection(s2)
print("Спільні елемегти для обох множин(intersection): ", s_s2inter)
print()

s_s2diff = s.difference(s2)
print("Елементи які є у першій множині, але відсутні у другій(difference()): ", s_s2diff)
print()

s_s2symm = s.symmetric_difference(s2)
print("Елементи що є  в одній з множин, але не в обох(symmetric_differnce()): ", s_s2symm)
print()

s_s2unionOperation = s | s2
print("Об'єднання двох множин (|): ", s_s2unionOperation)
print()

s_s2insertOperation = s & s2
print("Спільні елемегти для обох множин(&): ", s_s2insertOperation)
print()

s_s2diffOperation = s - s2
print("Елементи які є у першій множині, але відсутні у другій(-): ", s_s2diffOperation)
print()

s_s2symmOperation = s ^ s2
print("Елементи що є  в одній з множин, але не в обох(^): ", s_s2symmOperation)
print()

sett2 = {1, 2}
sett1 = {1, 2, 3}
#Порівняння множин
print("s < s2: ", sett1 < sett2)
print()

print("s > s2: ", sett1 > sett2)
print()

print("s <= s2: ", sett1 <= sett2)
print()

print("s >= s2: ", sett1 >= sett2)
print()

print("s == s2: ", sett1 == sett2 )
print()

p = [1, 45, 3, 2, 7, 4, 3, 5, 2, 1, 4 ]
l = list(s)
st = set(p)

print("Перетворення множини на ліст: ", l)
print()

print("Перетворення ліста на множину: ", st)
print()









