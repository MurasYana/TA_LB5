d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
dd = {'e': 5, 'f': 6, 'g': 7}
print(d.get('a'))
print(d.items())
for key, velues in d.items():
    print(key, velues, sep="-")
print()
for el in d.keys():
    print(el)
print()
for el in d.values():
    print(el)
print()

d.pop('c')
print(d)
print()

d.update(h= 45)
print(d)
print()

lk = list(d.keys())
print(lk)
print()

lv = list(d.values())
print(lv)





