def move_zeros(lst):
    number_of_zeros = lst.count(0)
    no_zeros_array = [x for x in lst if x != 0]
    for i in range(number_of_zeros):
        no_zeros_array.append(0)
    return no_zeros_array


print(move_zeros([4, 0, 0, 0, 5, 0, 0, 3]))

#print(move_zeros([1, 0, 1, 2, 0, 1, 3]))
# returns [1, 1, 2, 1, 3, 0, 0]
