def majorityElement(nums: list[int]) -> int:
    mapping = {}
    for num in nums:
        mapping[num] = 1
    result = max(mapping, key=mapping.get)
    return result


#input_nums = [3, 2, 3]
#output = 3
print(majorityElement([2, 2, 1, 1, 1, 2, 2]))
#input_nums = [2, 2, 1, 1, 1, 2, 2]
#output = 2