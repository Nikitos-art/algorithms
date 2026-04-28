import math

def decompose(n):
    def backtrack(target, start):
        if target == 0:
            return []
        for i in range(start, 0, -1):
            if i**2 <= target:
                remainder = target - i**2
                result = backtrack(remainder, i-1)
                if result is not None:
                    result.append(i)
                    return result
        return None
    target = n**2
    fin_res = backtrack(target, n-1)
    return fin_res


# Example usage
result = decompose(11)
if result is not None:
    squares = [x**2 for x in result]
    print("Longest sequence of squares:", squares)
else:
    print("No valid decomposition found.")


# import random
#
# def decompose(n):
#     counter = 1
#     final = n*n
#     result = []
#     while sum(result) != final:
#         cur_item = (n-counter)**2
#         result.append(cur_item)
#         counter += 1
#         if len(result) > 5:
#             return None
#     clean_result = sorted([math.sqrt(i) for i in result])
#     return clean_result