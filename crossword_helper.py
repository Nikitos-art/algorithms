import argparse
import re

parser = argparse.ArgumentParser()
parser.add_argument('-f', type=argparse.FileType('rt'), help='file path flag')
parser.add_argument('patterns', nargs='+', help='Enter any number of words separated by spaces.')


args = parser.parse_args()
file_path = args.f.name
patterns = args.patterns

patterns_list = [pattern.replace("?", ".") for pattern in patterns]
found_patterns = []

with open(file_path, 'r', encoding='utf-8') as file:
    lines = file.readlines()
    file_contents = ''.join(lines)

    for pattern in patterns_list:
        matches = re.findall(pattern, file_contents)
        found_patterns += matches

result = '\n'.join(found_patterns)
#9 matches for [ps]h??[bs]?:

# print(f"{len(result)} matches for {}")
print(result)


