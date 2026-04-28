def to_underscore(string):
    res = ""
    if isinstance(string, str):
        for index, symbol in enumerate(string):
            #print("***************", string.index(symbol), symbol)
            if symbol.isupper() and index == 0:
                res += str.lower(symbol)
            if symbol.isupper() and index != 0:
                res += "_" + str.lower(symbol)
            if symbol.islower():
                res += symbol
            if symbol == "_":
                res += symbol
            try:
                isinstance(int(symbol), int)
            except ValueError:
                pass
            else:
                res += str(symbol)
        return res
    else:
        return str(string)


a = 'OneOn'
#a = 'TestController'


print(to_underscore(a))
