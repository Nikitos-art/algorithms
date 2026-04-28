### April 26, 2024 
def isAnagram(word, arr):
    variations = [word[1]+word[0]+word[2], 
                  word[1]+word[2]+word[0], 
                  word[2]+word[1]+word[0],
                  word[2]+word[0]+word[1], 
                  word[0]+word[2]+word[1] 
                  ]
    for v in variations:
        if v in arr:
            return [word, v]
    return False
    

def group_anagrams(array):
    res = []
    for item in array:
        checked_item = isAnagram(item, array)
        if checked_item:
            res.append(checked_item)
        else:
            res.append([item])
    return res

input = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(input))
#output = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]