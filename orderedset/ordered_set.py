#from functools import partial
#import timeit
#import cProfile
#from collections import OrderedDict
import dis


class OrderedSet():
    def __init__(self, *iterable):
        super().__init__()
        if iterable:
            res = []
            seen = {}
            for i in iterable[0]:
                if i not in seen:
                    res.append(i)
                    seen[i] = True
            self.iterable = res
        else:
            self.iterable = iterable

    def __len__(self):
        return len(self.iterable)

    def __iter__(self):
        return iter(self.iterable)

    def __contains__(self, item):
        return item in self.iterable

    def __repr__(self):
        return f"OrderedSet({str(list(self.iterable))})"


# def timer(code, globals, number, repeat=5, setup=""):
#     return min(timeit.repeat(
#         code,
#         number=number,
#         repeat=repeat,
#         globals=globals,
#         setup=setup,
#     ))


# time = partial(timer, globals=globals(), number=3)
# small_set_time = time("OrderedSet([9999 for _ in range(700)])")
# large_set_time = time("OrderedSet([9999 + i for i in range(700)])")
# print(small_set_time * 7)
# print(large_set_time)
################################################
# numbers = OrderedSet([1, 2, 4, 2, 1, 4, 5])
# print(numbers)
# if 2 in numbers:
#     print(True)
################################################
test = OrderedSet([1, 3, 2, 4, 2, 1, 4, 5])
# test2 = OrderedSet(n ** 2 for n in [1, 2, 3, 4])
# print(test)
# print(test2)
dis.dis(OrderedSet)
# cProfile.run('OrderedSet([1, 3, 2, 4, 2, 1, 4, 5])')
# cProfile.run('OrderedSet(n ** 2 for n in [1, 2, 3, 4])')
##############################################
# ordered_words = ['these', 'are', 'words', 'in', 'an', 'order']
# print(*set(ordered_words))
# print(*OrderedSet(ordered_words))
##########################################
# words = OrderedSet(['repeated', 'words', 'are', 'not', 'repeated'])
# print(list(words))
# print(len(words))
