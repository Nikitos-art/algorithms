# def add(*args):
#     result = []
#     for i, j in zip(*args):
#         row = [x + y for x, y in zip(i, j)]
#         result.append(row)
#     return result


def add(*matrices):
    """Add corresponding numbers in given 2-D matrices."""
    combined = []
    for rows in zip(*matrices):
        print(rows)
        row = []
        for values in zip(*rows):
            row.append(sum(values))
        combined.append(row)
    return combined

m1 = [[6, 6], [3, 1]]
m2 = [[1, 2], [3, 4]]
m3 = [[2, 1], [3, 4]]

print(add(m1, m2, m3))

#m4 = [[9, 9], [9, 9]]
#m5 = [[31, 32], [27, 24]]
#add(m1, m2, m3), m4)
#add(m2, m3, m1, m1, m2, m4, m1), m5)

# matrix1 = [[1, -2, 3], [-4, 5, -6], [7, -8, 9]]
# matrix2 = [[1, 1, 0], [1, -2, 3], [-2, 2, -2]]
# print(add(matrix1, matrix2))


# matrix1 = [5]
# matrix2 = [-2]
# print(add(matrix1, matrix2))
#################################################
# matrix1 = [[1, -2], [-3, 4]]
# matrix2 = [[2, -1], [0, -1]]
# print(add(matrix1, matrix2))
#[[3, -3], [-3, 3]]
#[[2, -1, 3], [-3, 3, -3], [5, -6, 7]]