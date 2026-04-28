

# def find_duplicates(files, chunk_size=1024):
#     file1 = files[0]
#     rest = files[1:]
#     res = []
#     for file in rest:
#         with open(file1, 'rb') as f1, open(file, 'rb') as f2:
#             data1 = f1.read(chunk_size)
#             data2 = f2.read(chunk_size)
#             if not data1 and not data2 or data1 == data2 and file1 != file:
#                 res.append(file1)
#                 res.append(file)
#             if data1 != data2:
#                 pass
#     return list(set(res))


#print(find_duplicates(["file1.txt", "file2.txt", "file1.txt"]))


# import filecmp
#
#
# def find_duplicates(iterables):
#     duplicates = []
#     for i in range(len(iterables)):
#         if i > 0 and filecmp.cmp(iterables[0], iterables[i]):
#             duplicates.append(iterables[0])
#             duplicates.append(iterables[i])
#     print(duplicates)


#a = find_duplicates(["file1.txt", "file2.txt", "file3.txt", "file4.txt"])
#print(a)
###############################################################
# def find_duplicates(filenames):
#     [our_file, *other_files] = filenames
#     file_contents = Path(our_file).read_bytes()
#     matches = []
#     for filename in other_files:
#         if Path(filename).read_bytes() == file_contents:
#             matches.append(filename)
#     if matches:
#         return [[*matches, our_file]]
#     return []
###############################################################
# import filecmp
#
#
# def find_duplicates(filenames):
#     [our_file, *other_files] = filenames
#     matches = {
#         filename
#         for filename in other_files
#         if filecmp.cmp(our_file, filename, shallow=False)
#     }
#     if matches:
#         matches.add(our_file)
#         return [matches]
#     return []