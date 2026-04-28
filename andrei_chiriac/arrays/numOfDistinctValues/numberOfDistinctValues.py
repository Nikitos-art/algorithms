def numOfDistinctValues(listings):
    mapping = {}
    counter = 1
    for num in listings:
        if num not in mapping:
            mapping[num] = counter
        else:
            mapping[num] += 1
    return len(mapping)


inputNums = [1, 5, -3, 1, -4, 2, -4, 7, 7]
print(numOfDistinctValues(inputNums))
