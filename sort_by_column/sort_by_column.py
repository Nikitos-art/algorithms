import csv
import sys
from operator import itemgetter


print(sys.argv)

file_name, *column_number = sys.argv[1:]
numbers = [int(n) for n in column_number]


with open(file_name, 'r', encoding='utf-8') as f:
    csv_reader = csv.reader(f)
    sorted_rows = sorted(csv_reader, key=itemgetter(*numbers))
csv.writer(sys.stdout).writerows(sorted_rows)

