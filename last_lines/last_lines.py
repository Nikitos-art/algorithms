from io import DEFAULT_BUFFER_SIZE
import hashlib


from io import DEFAULT_BUFFER_SIZE


def last_lines(file_path):
    result = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for lin in file.readlines():
            result.insert(0, lin)
    for res in result:
        yield res



lines = last_lines('my_file.txt')
print(next(lines))
'And this is line 3\n'
print(next(lines))
'This is line 2\n'
print(next(lines))
'This is a file\n'

# for line in last_lines('my_file.txt'):
#     print(line, end='')
