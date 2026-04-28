def secondLargest(array):
    mapping = {}
    for number in array:
        if number not in mapping:
            mapping[number] = 1
        else:
            mapping[number] += 1
    result = sorted(list(mapping))[-2]
    return result


input = [2, 7, 11, 8, 11, 8, 3, 11, 13, 13, 13, 13]
print(secondLargest(input))
# output = 8 