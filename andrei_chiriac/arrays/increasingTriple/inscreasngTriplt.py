

def increasingTriplet(nums):
    for i in range(len(nums)-2):
        if nums[i] < nums[i+1] < nums[i+2]:
            return True
    return False


#input = [5,4,3,2,1]
#output = False
print(increasingTriplet([2,1,5,0,4,6]))
#input = [2,1,5,0,4,6]
#output = True