"""
Если даны два слова, сколько букв нужно убрать из них, чтобы получились анаграммы?
Слово является анаграммой другого слова, если они имеют одинаковые буквы (обычно в другом порядке).

Требуемый результат

First word : c od e w ar s (4 letters removed)
Second word : ha c k er r a nk (6 letters removed)
Result : 10

"""
from collections import Counter


def anagram_difference(w1, w2):
    w1 = sorted(w1.replace(" ", ""))
    w2 = sorted(w2.replace(" ", ""))

    return w1, w2
    # no_repeats = list(set(w1)) + list(set(w2))
    # c = Counter(no_repeats)
    # return c


word_1 = 'c od e w ar s'
word_2 = 'ha c k er r a nk'
print(anagram_difference(word_1, word_2))
################################ SOLUTION 1 ###############################
# def anagram_difference(w1, w2):
#     l1 = 26 * [0]
#     l2 = 26 * [0]
#     for i in range(len(w1)):
#         l1[ ord('a')-ord(w1[i]) ] += 1
#     for i in range(len(w2)):
#         l2[ ord('a')-ord(w2[i]) ] += 1
#     r = 0
#     for i in range(26):
#         r += abs( l1[i] - l2[i] )
#     return r
################################ SOLUTION 2 ###############################
# from collections import Counter
#
# def anagram_difference(w1, w2):
#     c1, c2 = Counter(w1), Counter(w2)
#     return sum(((c1 - c2) + (c2 - c1)).values())
