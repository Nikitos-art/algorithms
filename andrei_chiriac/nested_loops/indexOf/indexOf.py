

def indexOf(haystack, needle):
    for index, i in enumerate(haystack):
        if i + haystack[index+1] == needle:
            return haystack.index(i)
    return -1



haystack, needle = "hello", "ll"
# output = 2

# haystack = "aaaaa", needle = "bba"
# output = -1

print(indexOf(haystack, needle))


