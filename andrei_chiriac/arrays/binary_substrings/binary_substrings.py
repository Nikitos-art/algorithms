# Apr 27, 2024 # 
def countBinarySubstrings(input):
    len1 = 0
    len2 = 0
    solution = 0
    for i in range(1, len(input)):
        if input[i] == input[i-1]:
            len2 +=1
        else:
            solution += min(len1, len2)
            len1 = len2
            len2 = 1
    return solution 



#input = '00110011'
# output 6
input = "10101"
print(countBinarySubstrings(input))

#############
# def countBinarySubstrings(bstring):
#     counter = 0
#     res = []
#     for i in range(len(bstring) - 2):
#         if bstring[i] != bstring[i+1]:
#             counter += 1
#             res.append(bstring[i] + bstring[i+1])
#         elif bstring[i]+bstring[i+1] != bstring[i+2]+bstring[i+3]:
#             counter += 1
#             res.append(bstring[i]+bstring[i+1] + bstring[i+2]+bstring[i+3])
#     return res