
def maxValNumOccur(nums: list[int]) -> list[int]:
    res = []
    mapping = {}
    for i in nums:
        if i not in mapping:
            mapping[i] = 1
        else:
            mapping[i] += 1

    return [max(mapping, key=mapping.get), mapping[max(mapping, key=mapping.get)]]



inputNums = [2, 7, 11, 8, 11, 3, 11]
print(maxValNumOccur(inputNums))
#output [11, 3]
