"""
Переместите первую букву каждого слова в конец, а затем добавьте «ay» в конец слова.
Оставьте знаки препинания нетронутыми.

Требуемый результат

pigIt('Pig latin is cool'); // igPay atinlay siay oolcay
pigIt('Hello world !');     // elloHay orldway !

"""



# def pigLt(string):
#     string = string.split()
#     res = ""
#     for word in string:
#         for letter in word:
#             if word.index(letter) == 0:
#                 word2 = word[1:] + letter + "ay "
#                 res += word2
#     print(res)

"""

Решение по шаблону

def pig_it(text):
    res = []

    for i in text.split():
        if i.isalpha():
            res.append(i[1:]+i[0]+'ay')
        else:
            res.append(i)

    return ' '.join(res)



Метод str.split() возвращает список слов (подстрок) в строке, используя separator в качестве разделителя строки, в случе () пустых скобок сепаратором будет пробел.
Метод строки str.isalpha() возвращает True, если все символы в строке str являются буквенными и есть хотя бы один символ (строка не пустая и не состоит из одного пробела), в противном случае False.


Решение с Regular Expressions

import re
def pig_it(text):
    return re.sub(r'(\w{1})(\w*)', r'\2\1ay', text)



re библиотека для работы с регулярными выражениями
re.sub возвращает новую строку, полученную в результате замены по указанному шаблону.

"""
