from itertools import groupby

def findDuplicates(array):
    array.sort()
    grouped = groupby(array)
    duplicates = {key: len(list(group)) for key, group in grouped if len(list(group)) > 1}
    return list(duplicates)

input = [2, 3, 1, 1, 4, 3, 2, 1]
print(findDuplicates(input))

