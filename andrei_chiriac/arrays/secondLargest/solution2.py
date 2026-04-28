def secondLargest(array):
    largest = 0 
    secondLargest = 0 
    for num in array:
        if num > largest:
            secondLargest = largest
            largest = num 
        elif num > secondLargest and num != largest:
            secondLargest = num
            
    return secondLargest

input = [2, 7, 11, 8, 11, 8, 3, 11]
print(secondLargest(input))
# output = 8 