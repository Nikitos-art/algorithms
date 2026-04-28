from collections import Counter

def findDuplicates(array):
    element_counts = Counter(array)
    duplicates = {item: count for item, count in element_counts.items() if count > 1}
    return list(duplicates)

input = [2, 3, 1, 1, 4, 3, 2, 1]
print(findDuplicates(input))

