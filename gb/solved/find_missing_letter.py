"""
Напишите метод, который принимает на вход массив последовательных (возрастающих) букв и возвращает отсутствующую букву
в массиве. Вы всегда получите допустимый массив. И всегда будет отсутствовать ровно одна буква. Длина массива всегда
будет не менее 2. Массив всегда будет содержать буквы только в одном регистре.
Example:
["a","b","c","d","f"] -> "e"
["O","Q","R","S"] -> "P"
"""
abc = list("abcdefghijklmnopqrstuvwxyz")
print(abc)

# for i in abc:
#     abz.append(i.upper())



# find_missing_letter(["O", "Q", "R", "S"])
# find_missing_letter(["a","b","c","d","f"])


############################### SOLUTION 1 (My solution )##################################
# def find_missing_letter(array):
#     starter = array[0]
#     for i in abz[abz.index(starter):-1]:
#         try:
#             if i != array[array.index(i)]:
#                 print(i)
#         except ValueError:
#             print(i)
#             break
################################################# SOLUTION 2 ######################################
# def find_missing_letter(input):
#     alphabet = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
#     start = alphabet.index(input[0])
#     for i in range(len(input)):
#         if not input[i] == alphabet[start+i]:
#             return alphabet[start+i]

############################### SOLUTON 3 ###################################################
# def find_missing_letter(chars):
#     for i in range(len(chars) - 1):
#         if ord(chars[i]) != ord(chars[i + 1]) - 1:
#             return chr(ord(chars[i]) + 1)
