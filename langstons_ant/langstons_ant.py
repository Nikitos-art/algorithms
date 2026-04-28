import antigravity


def ant(grid, column, row, n, direction=0):
    res = []
    for i in range(n):
        current_field = [column, row]
        next_field = []

        res.append(i)
    return res


print(ant([[1]], 0, 0, 1, 0))
# [[0, 0]]
print(ant([[0]], 0, 0, 1, 0))
# [[0, 1]]
print(ant[[1]], 0, 0, 3, 0)
# [[0, 1], [0, 1]])
#####
# board = [
# [1, 0, 1],
# [0, 1, 0],
# [1, 0, 1],
# ]
# 1, 1, 5, 0,
# expected = [
# [0, 0, 0, 1],
# [1, 0, 0, 1],
# [0, 0, 1, 0],
# [1, 0, 1, 0],