import filecmp


def find_duplicates(iterables):
    duplicates = []
    for i in range(len(iterables)):
        if i > 0 and filecmp.cmp(iterables[0], iterables[i], shallow=False):
            duplicates.append(iterables[0])
            duplicates.append(iterables[i])
    return duplicates


print(find_duplicates(["file1.txt", "file1.txt"]))
