def rotate(nums):
    aux_value = nums[-1]
    for i in range(len(nums) -1, 0, -1):
        nums[i] = nums[i - 1]
    nums[0] = aux_value
    return nums


input = [1, 2, 3, 4, 5]
#output = [5, 1, 2, 3, 4]
#input = [4, -2, 14, 1]
print(rotate(input))
#input = [4, -2, 14, 1]
# output = [1, 4, -2, 14]