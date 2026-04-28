"""
Что такое анаграмма? Ну, два слова являются анаграммами друг друга, если они оба содержат одни и те же буквы. Например:
'абба' и 'бааб' == правда
'абба' и 'ббаа' == правда
'абба' и 'абба' == ложь
'абба' и 'абка' == ложь
Напишите функцию, которая найдет все анаграммы слова из списка. Вам будет дано два входа слово и массив со словами. Вы должны вернуть массив всех анаграмм или пустой массив, если их нет.

Требуемый результат

anagrams('abba', ['aabb', 'abcd', 'bbaa', 'dada']) => ['aabb', 'bbaa']
anagrams('racer', ['crazer', 'carer', 'racar', 'caers', 'racer']) => ['carer', 'racer']
anagrams('laser', ['lazing', 'lazy',  'lacer']) => []



Решение по шаблону

def anagrams(word, words):
    letter = { x : word.count(x) for x in word }
    result = []

    for i in words:
        letters = { x : i.count(x) for x in i }
        if letters == letter:
            result.append(i)

    return result



Dict comprehensions { } - Генераторы словарей аналогичны генераторам списков, но они используются для создания словарей.


Решение c filter

def anagrams(word, words):
    return filter(lambda x: sorted(word) == sorted(x), words)



Функция filter() принимает в качестве аргументов пользовательскую функцию и объект, элементы которого следует отфильтровать (может быть последовательностью или объектом поддерживающий итерирование



"""