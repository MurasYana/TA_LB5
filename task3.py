text = "Remove punctuation! Keep words?"
clean_text = text.replace('!', ' ').replace('?', ' ').replace('.', ' ')
words = clean_text.lower().split()
print("1.Список слів із рядка: ", words)
uniqWords = set(words)
print("2.Множина унікальних слів: ", uniqWords)
wordSort = sorted(words, key=len)
tupleWords = tuple(wordSort)
print("3.Кортеж слів відсортованих за дожиною: ", tupleWords)
dictWord = {}
for word in words:
    dictWord[word] = dictWord.get(word, 0) + 1

print("4.Побудувати словник частот появи слів: ", dictWord)
counts_list = []
totalWords = len(words)
uniqueWords = len(dictWord)
for word, count in dictWord.items():
    counts_list.append((count, word))

# Сортуємо за частотою (спадання)
counts_list.sort(reverse=True)

# Беремо топ-5
top_5 = counts_list[:5]
print("5.1.Загальна кількість слів: ", totalWords)
print("5.2.Кількість унукальних слів: ", uniqueWords)
print("5.3.Топ-5 найчастіших слів:")
for count, word in top_5:
    print(word, count, sep=":")


