# def findOnesConsequtiveOnes(nums: list[int]) -> list[int]:
#     cur_counter = 0
#     max_counter = 0
#     print(f"nums: {nums[:-1]} ")
#     for index, number in enumerate(nums[:-1]):
#         if number == nums[index+1]:
#             cur_counter += 1
#             max_counter += 1
#         else:
#             cur_counter = 0
#             max_counter = 0
#     print(max_counter+1)


#input_nums = [1, 1, 0, 0, 1, 1, 1]
#findOnesConsequtiveOnes(input_nums)
#output 3
# input_nums = [1, 0, 1, 1, 0, 1]
# findOnesConsequtiveOnes(input_nums)
# output 2
###############################
# import itertools

# def findOnesConsequtiveOnes(nums: list[int]) -> list[int]:
#     groups = itertools.groupby(nums)
#     longest_group = max(groups, key=lambda g: len(list(g[1])))
#     element, group = longest_group
#     consecutive_count = len(list(group))
#     print(longest_group)

# input_nums = [1, 1, 0, 0, 1, 1, 1]
# findOnesConsequtiveOnes(input_nums)
#output 3
#input_nums = [1, 0, 1, 1, 0, 1]
# output 2