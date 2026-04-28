def format_fixed_width(rows):
    column_lengths = [
        max(len(cell) for cell in col)
        for col in zip(*rows)
    ]
    return column_lengths


print(format_fixed_width([["Jane"], ["Mark"]]))
#print(format_fixed_width([['green', 'red'], ['blue', 'purple']]))
#print(format_fixed_width(["hello"]))
#print(format_fixed_width(["hi", "there"]))
#print(format_fixed_width([["hi", "there"]]))