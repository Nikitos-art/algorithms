import csv
import io


def condense_csv(path, id_name=None):
    if path is not None:
        string_io = io.StringIO(path)
        path = csv.reader(string_io)
        first_line = [id_name]
        other_lines = []
        for line in path:
            print(line, '__________________________')
            # l = "".join([el.replace(',', '|') for el in line[0][0:len(line[0])-1] if line[0][line[0].index(el) + 1] != " " and el != ","])
            # l = "".join(line).split(',')
            l = line[0].split(',')
            if l[0][1] not in first_line:
                first_line.append(l[0][1])
            if l[0][0] not in other_lines:
                other_lines.append(l[0][0])
            other_lines.append(l[0][2])

        joined_lines = [",".join(first_line), ",".join(other_lines[:len(first_line)]),
                        ",".join(other_lines[len(first_line):])]
        return "\n".join(joined_lines)

    else:
        return path


text = 'A,prop1,"value, with comma"\nA,prop2,value without comma'
print(condense_csv(text, id_name='Name'))

# Name,prop1,prop2
# A,"value, with comma",value without comma


# print(condense_csv(open('text.csv').read(), id_name='object'))
# condense_csv(open('another.txt').read(), id_name='Num')
# print(condense_csv(text, id_name='Num'))
