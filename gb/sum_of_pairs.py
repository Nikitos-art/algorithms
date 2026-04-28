"""
Учитывая список целых чисел и одно значение суммы,
верните первые два значения (анализируйте слева) в порядке появления, которые в сумме образуют сумму.

Требуемый результат

sum_pairs([11, 3, 7, 5],         10)
#              ^--^      3 + 7 = 10
== [3, 7]

sum_pairs([4, 3, 2, 3, 4],         6)
#          ^-----^         4 + 2 = 6, indices: 0, 2 *
#             ^-----^      3 + 3 = 6, indices: 1, 3
#                ^-----^   2 + 4 = 6, indices: 2, 4
#  * вся пара раньше, и, следовательно, это правильный ответ
== [4, 2]
"""


def sum_pairs():
    pass


sum_pairs()


"""
Решение по шаблону

def sum_pairs(ints, s):

  seen = set()
  
  for x in ints:
    if (s-x) in seen:
      return [s-x, x]
    seen.add(x)
  
  return None



Увеличение кол-во точек выхода return, увеличивает цикломатическую сложность, но читабельность важнее. Если в начале метода сразу прописаны условия при которых он возвращает какие-то фиксированные значения, бросает исключение и т.п., то это хорошо.


Решение c yield

def sum_pairs(ints, sum):
    iterated_ints = set()
    for i in shorten_list(ints):
        if sum - i in iterated_ints:
            return [sum - i, i]
        iterated_ints.add(i)

def shorten_list(ints):
    seen_once, seen_twice = set(), set()
    for i in ints:
        if i not in seen_once:
            seen_once.add(i)
            yield i
        elif i not in seen_twice:
            seen_twice.add(i)
            yield i



yield тип generator похож на тип iterator, но тип generator не хранит значения последовательности в памяти, а генерирует/вычисляет результат на лету - в ходе каждого вызова, тем самым экономит память и вычислительные ресурсы"""