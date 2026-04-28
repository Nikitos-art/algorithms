def majorityElement(nums: list[int]) -> int:
    sorted_arr = sorted(nums)
    counter = 0
    maxCounter = 0
    first_num = nums[0]
    champion = 0
    for num in sorted_arr[0:]:
        if num == first_num:
            counter += 1
        else:
            counter = 0
        maxCounter = max(maxCounter, counter)
        champion = num  
    return champion

#input_nums = [3, 2, 3]
#output = 3
print(majorityElement([3, 2, 3]))
#input_nums = [2, 2, 1, 1, 1, 2, 2]
#output = 2