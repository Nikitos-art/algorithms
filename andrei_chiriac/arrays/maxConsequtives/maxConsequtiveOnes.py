def findOnesConsequtiveOnes(nums: list[int]) -> list[int]:
    counter = 0
    solution = 0 
    for num in nums:
        if num == 1:
            counter += 1
        else:
            solution = max(solution, counter)
            counter = 0
        solution = max(solution, counter)
    return solution



print(findOnesConsequtiveOnes([1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1]))
#input_nums = [1, 1, 0, 0, 1, 1, 1]
#findOnesConsequtiveOnes(input_nums)
#output 3
#input_nums = [1, 0, 1, 1, 0, 1]
# output 2