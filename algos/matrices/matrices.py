def check_determinant(m):
    determinant = (m[0][0] * m[1][1]) - (m[0][1] * m[1][0])
    if determinant == 0:
        return True
    else:
        return False


def rearr(matrix1):
    a, b, c, d = matrix1[0][0], matrix1[0][1], matrix1[1][0], matrix1[1][1]
    print("m1 determinant", check_determinant(matrix1))
    print("abcd", a, b, c, d)
    matrix2 = [[b, a], [c, d]]
    print("matrix1", matrix1)
    print("matrix2", matrix2)
    matrix3 = [[a, b], [d, c]]
    matrix4 = [[b, a], [d, c]]
    matrices_list = [matrix1, matrix2, matrix3, matrix4]
    for ind, rearranged_matrix in enumerate(matrices_list):
        if check_determinant(rearranged_matrix):
            return rearranged_matrix
        else:
            pass


array = [[2, 1], [3, 6]]
print(rearr(array))
