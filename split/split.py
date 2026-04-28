import argparse
import itertools

parser = argparse.ArgumentParser(description='Accepts file name and other arguments')
parser.add_argument('file_name', type=str)

group = parser.add_mutually_exclusive_group()
group.add_argument('-l', '--lines', type=int, help='Number of lines')
group.add_argument('-C', '--characters', type=int, help='Max number of characters in a file')

args = parser.parse_args()
file_path = args.file_name


lines_count = 1000
if args.lines:
    lines_count = args.lines


def combs():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z']
    combinations = itertools.product(letters, repeat=2)
    for combination in combinations:
        yield ''.join(combination)


with open(file_path, "r", encoding="utf-8") as f:
    if args.characters:
        characters_count = args.characters
        total_chars_in_original_file = sum([len(one_line) for one_line in open(file_path)])
        number_of_files = int(total_chars_in_original_file / characters_count)
        lines = f.readlines()
        for i in range(number_of_files):
            with open(f"{file_path}.{list(combs())[i]}", "w", encoding="utf-8") as wf:
                for line in lines:
                    wf.writelines(line)
    else:
        lines = f.readlines()
        lines_total = len(lines)
        if lines_total > lines_count:
            number_of_files = int(lines_total / lines_count)
            low_div = 0
            high_div = lines_count
            for i in range(number_of_files):
                with open(f"{file_path}.{list(combs())[i]}", "w", encoding="utf-8") as wf:
                    wf.writelines(lines[low_div:high_div])
                    low_div = high_div
                    high_div += lines_count
        if lines_total <= lines_count:
            with open(f"{file_path}.aa", "w", encoding="utf-8") as wf:
                wf.writelines(lines)



