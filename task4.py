l = [13,26,13,39,52]
uniqueNumbers = []
for number in l:
    if number not in uniqueNumbers:
        uniqueNumbers.append(number)

print("1.Видалити дублікати зі збереженням порядку: ", uniqueNumbers)
parniNumbers = set([])
for num in l:
    if num % 2 == 0:
        parniNumbers.add(num)

print("2.Побудувати множину парних чисел: ", parniNumbers)
lSort = sorted(l)
tmin5 = tuple(lSort[:5])
print("3.Побудувати кортеж перших п’яти мінімальних чисел: ", tmin5)


dictNum = {}
for i in range(len(l)):
    dictNum[i] = l[i]
print("4.Створити словник позиція → значення: ", dictNum)
totalNum = len(l)
print("5.1.Кількість чисел: ", totalNum)
dictTotal = {}
for num in l:
    dictTotal[num] = dictTotal.get(num, 0) + 1

duplicates = {}
for num, count in dictTotal.items():
    if count > 1:
        duplicates[num] = count
print("5.2.Дублікати: ", duplicates)

l.sort()
print("5.3.Мінімум: ", l[0], "; Максимум: ", l[len(l)-1])
    









