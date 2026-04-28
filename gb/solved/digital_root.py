"""
Учитывая n, возьмите сумму цифр n. Если это значение имеет более одной цифры, продолжайте уменьшать таким образом,
пока не будет получено однозначное число. Ввод будет неотрицательным целым числом.

Требуемый результат

    16  -->  1 + 6 = 7
   942  -->  9 + 4 + 2 = 15  -->  1 + 5 = 6
132189  -->  1 + 3 + 2 + 1 + 8 + 9 = 24  -->  2 + 4 = 6
493193  -->  4 + 9 + 3 + 1 + 9 + 3 = 29  -->  2 + 9 = 11  -->  1 + 1 = 2
"""


def digital_root(n):
    while n > 9:
        n = sum(map(int,str(n)))
    return n


print(digital_root(493193))

############################### SOLUTION 1 (my solution) #######################
# def digital_root(integer):
#     str_int = [int(i) for i in list(str(integer))]
#     flag = False
#     while not flag:
#         if sum(str_int) > 10:
#             str_int = sum(str_int)
#             cheater = sum([int(i) for i in list(str(str_int))])
#             return sum([int(i) for i in list(str(cheater))])
#         else:
#             return sum(str_int)
############################## SOLUTION 2 (my solution) #########################
# def digital_root(integer):
#     a = sum([int(i) for i in list(str(integer))])
#     while a > 10:
#         a = sum([int(i) for i in list(str(a))])
#     return a
############################## SOLUTION 3 #########################
# def digital_root(n):
#     root = 0
#     for d in str(n):
#         root += int(d)
#     if len(str(root)) > 1:
#         root = digital_root(root)
#     return root
############################# SOLUTION 4 (map solution) #############
# def digital_root(n):
#     while n > 9:
#         n = sum(map(int,str(n)))
#     return n
############################# SOLUTION 5 (recursion) ################
# def digital_root(n):
#     return n if n < 10 else digital_root(sum(map(int,str(n))))
