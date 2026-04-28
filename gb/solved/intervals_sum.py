"""
Напишите функцию которая принимает массив интервалов и возвращает сумму всех длин интервалов. Перекрывающиеся интервалы
следует учитывать только один раз. Интервалы представлены парой целых чисел в виде массива. Первое значение интервала
всегда будет меньше второго значения.

Пример интервала: [1, 5] — это интервал от 1 до 5. Длина этого интервала равна 4.

Требуемый результат

sumIntervals( [
   [1,2],
   [6, 10],
   [11, 15]
] ); // => 9

sumIntervals( [
   [1,4],
   [7, 10],
   [3, 5]
] ); // => 7

sumIntervals( [
   [1,5],
   [10, 20],
   [1, 6],
   [16, 19],
   [5, 11]
] ); // => 19

"""
import dis
import cProfile

from itertools import chain


def sum_of_intervals(intervals):
    return len(set(chain.from_iterable(range(*i) for i in intervals)))


# print(sum_of_intervals([[1, 4],
#                         [7, 10],
#                         [3, 5]]))
# // => 7

# print(sum_of_intervals( [
#    [1,2],
#    [6, 10],
#    [11, 15]
# ] ))

# => 9


print(sum_of_intervals([[1, 5], [10, 20], [1, 6], [16, 19], [5, 11]]))
# cProfile.run('sumIntervals([[1, 5], [10, 20], [1, 6], [16, 19], [5, 11]])')

# cProfile.run('')
# dis.show_code(sumIntervals)


# print(sumIntervals([
#     [1, 5],
#     [10, 20],
#     [1, 6],
#     [16, 19],
#     [5, 11]
# ]))
############################# 1st TRY ###############################
# def sumIntervals(matrix):
#     res = 0
#     for i in matrix:
#         print(matrix[matrix.index(i):])
#         if i[0] in matrix[matrix.index(i):] or i[1] in matrix[matrix.index(i):]:
#             res += 1
#         else:
#             res += i[1] - i[0]
#     return res
############################## 2nd try ###########################
# def sumIntervals(matrix):
#     res = matrix
#     res_2 = 0
#     for ind, elem in enumerate(res):
#         if ind + 1 < len(res) and ind - 1 >= 0:
#             compare_1 = elem[1]
#             compare_2 = res[ind+1][0]
#             print(compare_1, compare_2)
#             if compare_1 < compare_2:
#                 res_2 += 1
#             else:
#                 res_2 += elem[1] - elem[0]
#         elif elem <
#             res_2 += elem[1] - elem[0]
#
#     return res_2
############################## SOLUTION (not mine) ############################
# def sum_of_intervals(intervals):
#     s, top = 0, float("-inf")
#     for a, b in sorted(intervals):
#         print(a, b)
#         if top < a:
#             top = a
#         if top < b:
#             s, top = s + b - top, b
#     return s
############################## SOLUTON 2 ############################3
# from itertools import chain
#
# def sum_of_intervals(intervals):
#     return len(set(chain.from_iterable(range(*i) for i in intervals)))
