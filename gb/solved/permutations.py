"""
В этой задаче вы должны создать все перестановки непустой входной строки и удалить дубликаты, если они есть.
Это означает, что вы должны перетасовать все буквы из ввода во всех возможных порядках.

Требуемый результат

* With input 'a'
* Your function should return: ['a']
* With input 'ab'
* Your function should return ['ab', 'ba']
* With input 'aabb'
* Your function should return ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa']
"""


def permutations(s):
    if len(s) == 1: return [s]
    result = []
    for i, v in enumerate(s):
        result += [v + p for p in permutations(s[:i] + s[i + 1:])]
    return list(set(result))


print(permutations('aabb'))
################################ SOLUTION 1 (my first) ##############################
# def permutations(string):
#     res = []
#     string_list = list(string)
#     for i in range(30):
#         random.shuffle(string_list)
#         elem_to_append = str("".join(string_list))
#         if elem_to_append not in res:
#             res.append(elem_to_append)
#     return f"There are {len(res)} elements : {res}"
################################ SOLUTION 2 ##############################

# def permutations(string):
#     if len(string) == 1:
#         return set(string)
#     else:
#         first = string[0]
#         rest = permutations(string[1:])
#         result = set()
#         for i in range(0, len(string)):
#             for p in rest:
#                 result.add(p[0:i] + first + p[i:])
#         return result

################################ SOLUTION 3 ##############################
# import itertools
#
# def permutation(string):
#     res = set()
#     for i in itertools.permutations(string):
#         res.add("".join(i))
#     return list(res)
################################ SOLUTION 4 ###############################

# def permutations(s):
#     if len(s) == 1: return [s]
#     result = []
#     for i, v in enumerate(s):
#         result += [v + p for p in permutations(s[:i] + s[i + 1:])]
#     return list(set(result))