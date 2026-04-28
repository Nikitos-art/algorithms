def format_fixed_width(rows):
    if rows:
        column_lengths = [0] * len(rows[0])
    else:
        column_lengths = []
    for row in rows:
        for i, cell in enumerate(row):
            column_lengths[i] = max(len(cell), column_lengths[i])
    output = ""
    for row in rows:
        for i, cell in enumerate(row):
            output += cell.ljust(column_lengths[i] + 2)
        output = output.rstrip() + "\n"
    return output.rstrip()

# print(format_fixed_width([["Jane"], ["Mark"]]))
print(format_fixed_width([['green', 'red'], ['blue', 'purple']]))
# print(format_fixed_width(["hello"]))
# print(format_fixed_width(["hi", "there"]))
# print(format_fixed_width([["hi", "there"]]))
#############################################################################################
# def format_fixed_width(iterable, padding=2, widths=None):
#     if not iterable:
#         return ""
#
#     res = ""
#     max_len_multi = max([len(i[0]) for i in iterable])
#     row_num = sum(isinstance(i, list) for i in iterable)
#     first_row_max = 0
#     checker = [i for i in iterable if "" in i]
#
#     for ind, i in enumerate(iterable):
#         columns_count = len(i)
#         first_elem = i[0]
#         ### two rows one element
#         if row_num == 2 and columns_count == 1:
#             if ind == 0:
#                 res += str(first_elem) + "\n"
#             if ind == 1:
#                 res += str(first_elem)
#
#         ### two rows two elements
#         if row_num == 2 and columns_count == 2:
#             max_len = len(first_elem)
#             if first_row_max < max_len:
#                 first_row_max = max_len
#                 res += str(first_elem) + " " * padding + str(i[1]).rstrip() + "\n"
#             else:
#                 res += str(first_elem) + " " * (first_row_max - padding) + str(i[1]).rstrip()
#
#         ### one row one element
#         if row_num == 1 and columns_count != 2:
#             res += str(first_elem).rstrip()
#
#         ### one row two elements
#         if row_num == 1 and columns_count == 2:
#             res += str(first_elem) + " " * padding + str(i[1]).rstrip()
#
#         ### three rows two elements
#         if row_num == 3 and columns_count == 2:
#             max_len = len(first_elem)
#             if max_len_multi > max_len:
#                 res += str(first_elem) + " " * (max_len_multi - padding) + str(i[1]).rstrip() + "\n"
#             else:
#                 res += str(first_elem) + " " * padding + str(i[1]).rstrip()
#
#         ### 3 by 3 and empty elements
#         if checker:
#             first_column_max = max([len(first_elem) for i in iterable])
#             second_column_max = max([len(i[1]) for i in iterable])
#             third_column_max = max([len(i[2]) for i in iterable])
#             if widths is None:
#                 if ind == 0:
#                     if '' in i:
#                         res += str(first_elem) + " " * (padding + first_column_max - len(first_elem)) + " " * (
#                                 padding + second_column_max) + str(i[2]) + "\n"
#                     else:
#                         res += str(first_elem) + " " * (padding + first_column_max - len(first_elem)) + str(i[1]) + " " * (
#                                 padding + second_column_max - len(first_elem)) + str(i[2]) + "\n"
#
#                 if ind == 1 and '' not in i:
#                     res += str(first_elem) + " " * (padding + first_column_max - len(first_elem)) + str(i[1]) + " " * padding + str(
#                         i[2]) + "\n"
#
#                 if ind == 2:
#                     if first_elem == '':
#                         res += " " * (first_column_max + padding) + str(i[1]) + " " * padding + str(i[2]).rstrip()
#                     if i[1] == '':
#                         res += str(first_elem) + " " * (first_column_max + padding) + str(i[1]) + " " * (
#                                 padding + second_column_max - len(first_elem)) + str(i[2]).rstrip()
#             if widths:
#                 if padding == 2:
#                     if ind == 0:
#                         if "" in i:
#                             res += str(first_elem) + " " * (
#                                         widths[0] - first_column_max + padding + second_column_max) + " " * (
#                                            widths[1] - third_column_max + padding) + str(i[2]) + "\n"
#                         if "" not in i:
#                             res += str(first_elem) + " " * (widths[0] - first_column_max + padding) + str(i[1]) + " " * (
#                                     widths[1] - second_column_max + padding) + str(i[2]) + "\n"
#
#                     if ind == 1:
#                         if "" not in i:
#                             res += str(first_elem) + " " * (widths[0] - first_column_max + padding) + str(i[1]) + " " * (
#                                     widths[1] - second_column_max + padding) + str(i[2]).rstrip()
#                         if "" in i:
#                             res += " " * (widths[0] - first_column_max + padding + first_column_max) + str(
#                                 i[1]) + " " * (
#                                            widths[1] - second_column_max + padding) + str(i[2]).rstrip()
#
#                 if padding == 1:
#                     if ind == 0:
#                         res += str(first_elem) + " " * (widths[0] - len(first_elem) + padding) + " " * (widths[1] + padding) + str(
#                             i[2]) + "\n"
#                     if ind == 1:
#                         res += str(first_elem) + " " * (widths[0] - first_column_max + padding) + str(i[1]) + " " * (
#                                 widths[1] - second_column_max + padding) + str(i[2]) + "\n"
#                     if ind == 2:
#                         res += " " * (widths[0] - first_column_max + padding + first_column_max) + str(i[1]) + " " * (
#                                 widths[1] - second_column_max + padding) + str(i[2]).rstrip()
#
#     return res
################################################################################################


# print(format_fixed_width([
#     ["Jane", "", "Austen"],
#     ["Samuel", "Langhorne", "Clemens"],
#     ["", "Charlotte", "Brontë"]
# ], widths=[8, 10, 10], padding=1))



# print(format_fixed_width([
#                 ["Samuel", "Langhorne", "Clemens"],
#                 ["", "Charlotte", "Brontë"]
#             ], widths=[10, 10, 10]))


# rows = [["Jane", "", "Austen"], ["Samuel", "Langhorne", "Clemens"]]
# print(format_fixed_width(rows, widths=[10, 10, 10]))


# rows = [['Robyn', 'Henry', 'Lawrence'], ['John', 'Barbara', 'Gross'], ['Jennifer', '', 'Bixler']]
# print(format_fixed_width(rows))
# print(format_fixed_width(rows, padding=3))

# print(format_fixed_width([
#                 ["Jane", "", "Austen"],
#                 ["Samuel", "Langhorne", "Clemens"],
#                 ["", "Charlotte", "Brontë"]
#             ]))

# print(format_fixed_width([]))
# print(format_fixed_width([
#                 ["Jane", "Austen"],
#                 ["Mark", "Twain"],
#                 ["Charlotte", "Brontë"]
#             ]))

# print(format_fixed_width([["Jane"], ["Mark"]]))
# print(format_fixed_width([['green', 'red'], ['blue', 'purple']]))
# print(format_fixed_width(["hello"]))
# print(format_fixed_width(["hi", "there"]))
# print(format_fixed_width([["hi", "there"]]))
##############################################################################################
