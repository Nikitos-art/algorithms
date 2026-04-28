def singleNumber(listing):
    mapping = {}
    counter = 1 
    for num in listing:
        if num not in mapping:
            mapping[num] = counter
        else:
            mapping[num] += 1
    for key, val in mapping.items():
        if val == 1:
            return key


# inout nums = [2,2,1]
# output 1
# inout nums = [4,1,2,1,2]
# output 1 

print(singleNumber([4,1,2,1,2]))