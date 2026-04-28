import numpy as np
import random


def rearr(matrix):
    size = len(matrix)
    list_of_elements = [j for i in matrix for j in i]
    random.shuffle(list_of_elements)
    my_matrix = np.array(list_of_elements).reshape(size, size)
    counter = 0
    while int(np.linalg.det(my_matrix)) != 0:
        random.shuffle(list_of_elements)
        my_matrix = np.array(list_of_elements).reshape(size, size)
        counter += 1
        print(counter)
        if counter > 100:
            return -1
    return my_matrix


# array = [[2, 1], [3, 6]]
#array = [[7, 1, 4], [8, 2, 3], [5, 6, 9]]
array = [[5, 2], [7, 3]]
print(rearr(array))