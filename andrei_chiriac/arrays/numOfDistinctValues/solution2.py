def numOfDistinctValues(listings):
    new_array = []
    for num in listings:
        if num not in new_array:
            new_array.append(num)
    return len(new_array)


inputNums = [1, 5, -3, 1, -4, 2, -4, 7, 7]
print(numOfDistinctValues(inputNums))
