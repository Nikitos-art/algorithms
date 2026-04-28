def sum(nums):
    if not nums:
        return 0
    return sum(nums[:-1]) + nums[-1]

print(sum([1, 2, 3, 4, 5]))