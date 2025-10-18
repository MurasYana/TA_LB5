t = (1, 2, 2, 3)
#доступ до елементів
print("Виведення другого елементу кортежу: ", t[1])
#властивість незмінності
try:
    t[0] = 99
except TypeError as e:
    print("Спроба змінити елемент викликає помилку: ", e)
#+ *
t2 = (2, 6)
t_concat = t + t2
print("Додавання: ",t_concat)
t_reapet = t2 * 3
print("Повторення кортежу t2 три рази: ",t_reapet)
#count()
count = t.count(2)
print("Скільки разів у кортежі t з'являється 2: ", count)
#index()
index2 = t.index(2)
print("Перше входження двійки у t за індексом: ", index2)
#перетоврення у list
tlist = list(t)
print("Перетворення кортежу у ліст: ",tlist)


