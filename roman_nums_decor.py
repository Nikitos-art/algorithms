single = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}

double = {
    'IV': 4,
    'IX': 9,
    'XL': 40,
    'XC': 90,
    'CD': 400,
    'CM': 900,
}

def solution(roman):
    roman = list(roman)
    roman.append('#')
    roman_2 = []

    for index, r in enumerate(roman):
        if index != len(roman) - 1:
            elem = r + roman[index + 1]
            if elem in double:
                roman_2.append(elem)
                roman[roman.index(elem[0])] = '#'
                roman[roman.index(elem[1])] = '#'

    result = 0
    result += sum([double[el] for el in roman_2])
    result += sum([single[el] for el in roman if el != '#'])

    return result


#print(solution('CXCIV')) ### 194
#print(solution('CCXLII')) ### 242

#print(solution('CMLXII'))  ## 962
#print(solution('MCDXIV')) ## 1414
# # print('___________________________________')
#print(solution('MDCXIV')) ## 1614
#print(solution('XXI')) ## 21
#print(solution('VI')) ## 6
#print(solution('I')) ## 1
#print(solution('IV')) ## 4
#print(solution('MMVIII')) ## 2008
#print(solution('MDCLXVI')) ## 1666