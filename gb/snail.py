"""
Учитывая массив n x n, вернуть элементы массива, расположенные от самых внешних элементов до среднего элемента,
перемещаясь по часовой стрелке.

Требуемый результат

array = [[1,2,3],
         [8,9,4],
         [7,6,5]]
snail(array) #=> [1,2,3,4,5,6,7,8,9]
"""
import numpy as np


def snail(array):
    m = []
    array = np.array(array)
    while len(array) > 0:
        m += array[0].tolist()
        array = np.rot90(array[1:])
        print(array)
    return m


array = [[1, 2, 3],
         [10, 11, 4],
         [9, 12, 5],
         [8, 7, 6]]

print(snail(array))

# def snail(snail_map):
#     arr = []
#     while snail_map:
#         arr += snail_map.pop(0)
#         snail_map = list(zip(*snail_map))
#         snail_map.reverse()
#     print(arr)
#
#
# array = [[1, 2, 3],
#          [8, 9, 4],
#          [7, 6, 5]]
#
# snail(array)


"""
Решение c zip

def snail(snail_map):
    arr = []
    while snail_map:
        arr += snail_map.pop(0)
        snail_map = list(zip(*snail_map))
        snail_map.reverse()
    return arr



pop() Метод позволяет получить элемент по индексу удаляя его из последовательности. Метод sequence.pop() возвращает 
значение элемента с индексом i, а также удаляет его из последовательности sequence.
zip() создает итератор кортежей, который объединяет элементы каждой из переданных последовательностей *iterables.
reverse() позволяет развернуть элементы последовательности. Метод  изменяет последовательность не копируя для экономии 
памяти



### Решение c numpy

```js
import numpy as np

def snail(array):
    m = []
    array = np.array(array)
    while len(array) > 0:
        m += array[0].tolist()
        array = np.rot90(array[1:])
    return m



NumPy — это библиотека языка Python, добавляющая поддержку больших многомерных массивов и матриц, 
вместе с большой библиотекой высокоуровневых (и очень быстрых) математических функций для операций с этими массивами.

"""


############################################
# m1 = np.ones((5, 5))
# m2 = np.zeros((3, 3))
# m2[1,1] = 9
#
#
# m1[1:4, 1:4] = m2
# print(m1)
# matrix = np.array([[1, 1, 1, 1, 1], [1, 0, 0, 0, 1], [1, 0, 9, 0, 1], [1, 0, 0, 0, 1], [1, 1, 1, 1, 1]])
#################################################################################################
# matrix = np.ones((5, 5))
# matrix[1:4, 3] = np.zeros(3)
# matrix[1:4, 1] = np.zeros(3)
# matrix[1:2, 2] = np.zeros(1)
# matrix[3:4, 2] = np.zeros(1)
# matrix[2:3, 2] = 9
# print(matrix)
