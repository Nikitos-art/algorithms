# Apr 26, 2024

def countBinarySubstrings(bstring):
    counter = 0
    res = []
    for i in range(len(bstring) - 1):
        if bstring[i] != bstring[i+1]:
            counter += 1
            res.append(bstring[i] + bstring[i+1])
        elif bstring[i]+bstring[i+1] != bstring[i+2]+bstring[i+3]:
            counter += 1
            res.append(bstring[i]+bstring[i+1] + bstring[i+2]+bstring[i+3])
    return res

#input = '00110011'
# output 6
#input = "10101"
print(countBinarySubstrings(input))