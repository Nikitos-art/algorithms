
def findDuplicates(nums):
    sorted_array = sorted(nums)
    result = []
    for i in range(len(sorted_array)-1):
        if sorted_array[i] == sorted_array[i+1]:
            result.append(sorted_array[i])
    return set(result)

input = [2, 3, 1, 1, 4, 3, 2, 1]
print(findDuplicates(input))
# output =  [2, 1, 3]