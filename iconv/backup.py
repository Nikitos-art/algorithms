import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument('input_file', help='input file')
parser.add_argument('-o', '--output', required=False, help='optional output file')
parser.add_argument('-f', '--from-code', required=False, help='customize input encoding')
parser.add_argument('-t', '--to-code', required=False, help='customize output encoding')
args = parser.parse_args()
in_file = args.input_file
out_file = args.output


in_encoding, out_encoding = 'utf-8', 'utf-8'

if args.from_code:
    in_encoding = args.from_code

if args.to_code:
    out_encoding = args.to_code

with open(in_file, 'rb') as incoming_file:
    binary_data = incoming_file.read()
    text_data = binary_data.decode(in_encoding)

if args.output:
    with open(out_file, 'wb') as outcoming_file:
        binary_data = text_data.encode(out_encoding)
        outcoming_file.write(binary_data)
else:
    output_data = text_data.encode(out_encoding)
    print(output_data)

# python3 iconv.py -f utf-16be -t utf-32le'
# python3 iconv.py utf16le_file.txt -f utf-16le
# python3 iconv.py utf8_file.txt -f utf-8 -o utf16le_file.txt -t utf-16le
# python3 iconv.py utf8_file.txt --from-code=utf-8 --output=utf16le_file.txt --to-code=utf-16le