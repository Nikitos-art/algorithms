# anagram = if their sorted values are the same

def group_anagrams(array):
    res = []
    for word in array:
        item_to_append = []
        for i in range(len(array)):
            if sorted(array[i]) == sorted(word):
                item_to_append.append(array[i])
        if item_to_append not in res:           
            res.append(item_to_append)
    return res

input = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(input))
#output = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]