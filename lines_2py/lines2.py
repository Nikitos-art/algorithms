import argparse
import os


parser = argparse.ArgumentParser()
parser.add_argument('path_to_file', help='Path to the input file')
args = parser.parse_args()
file_path = args.path_to_file


def get_extensions():
    extensions = []
    for root, directories, filenames in os.walk(file_path):
        for filename in filenames:
            if filename.endswith('pyc'):
                continue
            _, extension = os.path.splitext(filename)
            if extension not in extensions:
                extensions.append(extension)
    return extensions


def get_rows():
    extensions = get_extensions()
    rows = [["Extension", "Files", "Lines", "Non-blank"]]
    total_files, total_lines, total_non_blank = 0, 0, 0
    files, lines, non_blank = 0, 0, 0
    scanned = []
    for extension in extensions:
        for root, directories, filenames in os.walk(file_path):
            for filename in filenames:
                if filename.endswith('pyc'):
                    continue
                _, ext = os.path.splitext(filename)
                if extension == ext and f"{root}/{filename}" not in scanned:
                    scanned.append(f"{root}/{filename}")
                    files += 1
                    with open(f"{root}/{filename}", 'r', encoding='utf-8') as read_file:
                        for line in read_file:
                            lines += 1
                            if line.strip() != '':
                                non_blank += 1

        rows.append([str(extension[1:]), str(files), str(lines), str(non_blank)])
        total_files += files
        total_lines += lines
        total_non_blank += non_blank
        files *= 0
        lines *= 0
        non_blank *= 0

    rows.append(["Total", str(total_files), str(total_lines), str(total_non_blank)])
    return rows


def formatter():
    all_rows = get_rows()
    column_lengths = [max(len(cell) for cell in col) for col in zip(*all_rows)]
    out_put = ""
    for row in all_rows:
        for index, (column, length) in enumerate(zip(row, column_lengths)):
            if index == 0:
                out_put += column.ljust(length)
            else:
                out_put += column.rjust(length + 4)
        out_put = out_put.rstrip() + "\n"
    return out_put.rstrip()


print(formatter())
