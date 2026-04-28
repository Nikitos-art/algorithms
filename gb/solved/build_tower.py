"""
Постройте башню в форме пирамиды, учитывая положительное целое число этажей. Башенный блок представлен символом «*».

Требуемый результат
Например, башня в 3 этажа выглядит так:

  "  *  ",
  " *** ",
  "*****"

"""


def tower_builder(n_floors):
    width = 2*n_floors-1
    return [("*"*(2*level+1)).center(width) for level in range(n_floors)]


a = tower_builder(7)
for i in a:
    print(i)
########################## SOLUTION 1 (my solution) ##################
# def build_tower(story):
#     string = ""
#     for i in range(story):
#         if i == 0:
#             string = string + '*'
#             print(string.center(len(string) + (story + 2)))
#         else:
#             string = string + '**'
#             print(string.center(len(string) + (story - i)))
######################### SOLUTION 2 #####################################
# def tower_builder(n_floors):
#     floors = []
#     for i in range(n_floors):
#         n_floors -= 1
#         floors.append(' ' * n_floors + '*' * (i * 2 + 1) + ' ' * n_floors)
#
#     return floors
########################## SOLUTION 3 ##################################
# def tower_builder(n_floors):
#     width = 2*n_floors-1
#     return [("*"*(2*level+1)).center(width) for level in range(n_floors)]