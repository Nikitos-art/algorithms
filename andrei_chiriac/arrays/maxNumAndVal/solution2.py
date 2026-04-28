from collections import Counter


def maxValNumOccur(nums: list[int]) -> list[int]:
    counter = Counter(inputNums)
    most_common = counter.most_common(1) 
    return most_common


inputNums = [2, 7, 11, 8, 11, 3, 11]
print(maxValNumOccur(inputNums))