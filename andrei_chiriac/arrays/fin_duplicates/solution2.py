
def findDuplicates(nums):
    mapping = {}
    for num in nums:
        if num not in mapping:
            mapping[num] = 1
        else:
            mapping[num] += 1

    for key, value in mapping.items():
        if value == 1:
            del mapping[key]
            return list(mapping)

input = [2, 3, 1, 1, 4, 3, 2, 1]
print(findDuplicates(input))
# output =  [2, 1, 3]