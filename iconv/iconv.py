import argparse
import sys
import io
import fileinput

parser = argparse.ArgumentParser()
parser.add_argument('input_file', nargs='?', default='-')
parser.add_argument('-o', '--output', required=False, help='optional output file')
parser.add_argument('-f', '--from-code', required=False, help='customize input encoding')
parser.add_argument('-t', '--to-code', required=False, help='customize output encoding')
args = parser.parse_args()

out_file = args.output

in_encoding, out_encoding = 'utf-8', 'utf-8'

if args.from_code:
    in_encoding = args.from_code
if args.to_code:
    out_encoding = args.to_code



if args.input_file == '-':
    incoming_file = io.TextIOWrapper(fileinput.input(mode='rb'), encoding=in_encoding)
    #incoming_file = open(0, 'rb')
else:
    incoming_file = io.TextIOWrapper(open(args.input_file, 'rb'), encoding=in_encoding)
    #incoming_file = open(args.input_file, 'rb')

text_data = incoming_file.read()
#binary_data = incoming_file.read()
#text_data = binary_data.decode(in_encoding)


if args.output:
    with open(out_file, 'wb') as outcoming_file:
        #binary_data = text_data.encode(out_encoding)
        outcoming_file.write(text_data)
else:
    sys.stdout.buffer.write(text_data.encode(out_encoding))
    #sys.stdout.buffer.write(text_data.encode(out_encoding))



# cat other.txt | pyhton3 iconv.py -t utf-32be -o utf-32be

# cat utf16le_file.txt | python3 iconv.py -f utf-16le
# ¡Hi!

# cat utf16le_file.txt | python3 iconv.py -f utf-16le -
# ¡Hi!

#python3 iconv.py utf16le_file.txt -f utf-16le
#¡Hi!

# python3 iconv.py -f utf-16be -t utf-32le'
# python3 iconv.py utf16le_file.txt -f utf-16le
# python3 iconv.py utf8_file.txt -f utf-8 -o utf16le_file.txt -t utf-16le
# python3 iconv.py utf8_file.txt --from-code=utf-8 --output=utf16le_file.txt --to-code=utf-16le