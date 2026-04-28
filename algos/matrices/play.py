def add(*args):
    matrix_size = len(args[0])
    if matrix_size == 1:
        res = []
        for i, j in zip(*args):
            res.append([i+j])
        return res
    if matrix_size == 2:
        res = []
        for index, (i, j) in enumerate(zip(*args)):
            if index == 1:
                res.append([i[index] + j[index], i[index-1] + j[index-1]])
            else:
                res.append([i[index] + j[index], i[index+1] + j[index+1]])
        return res
    elif matrix_size == 3:
        res = []
        for index, (i, j) in enumerate(zip(*args)):
            if index == 0:
                res.append([i[index] + j[index], i[index+1] + j[index+1], i[index+2] + j[index+2]])
            elif index == 1:
                res.append([i[index-1] + j[index-1], i[index] + j[index], i[index+1] + j[index+1]])
            elif index == 2:
                res.append([i[index-2] + j[index-2], i[index-1] + j[index-1], i[index] + j[index]])
        return res
