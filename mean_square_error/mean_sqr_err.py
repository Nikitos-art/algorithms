
def solution(array_a, array_b):
    res = 0
    arr_len = len(array_a)
    for num in range(arr_len):
        a_num = array_a[num]
        b_num = array_b[num]
        if a_num > b_num:
            res += (a_num - b_num) ** 2
        if b_num > a_num:
            res += (b_num - a_num) ** 2

    return int(res) / int(arr_len)


# a = [1, 2, 3]
# b = [4, 5, 6]

# a = [10, 20, 10, 2]
# b = [10, 25, 5, -2]
a = [-1, 0]
b = [0, -1]
print(solution(a, b))

# [1, 2, 3], [4, 5, 6]              -->   9   because (9 + 9 + 9) / 3
# [10, 20, 10, 2], [10, 25, 5, -2]  -->  16.5 because (0 + 25 + 25 + 16) / 4
# [-1, 0], [0, -1]                  -->   1   because (1 + 1) / 2