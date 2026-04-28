open_list = ["[", "{", "("]
close_list = ["]", "}", ")"]


def valid_braces(string):
    stack = []
    for i in string:
        if i in open_list:
            stack.append(i)
        elif i in close_list:
            pos = close_list.index(i)
            if (len(stack) > 0) and (open_list[pos] == stack[len(stack) - 1]):
                stack.pop()
            else:
                return False
    if len(stack) == 0:
        return True
    else:
        return False


a = "(){}[]"
b = "([{}])"
c = "(}"
d = "[(])"
e = "[({})](]"

print(valid_braces(a))

# "(){}[]"   =>  True
# "([{}])"   =>  True
# "(}"       =>  False
# "[(])"     =>  False
# "[({})](]" =>  False


#########################################
# def valid_braces(string):
#     stack = []
#     for i in string:
#         if i in open_list:
#             stack.append(i)
#         elif i in close_list:
#             pos = close_list.index(i)
#             if (len(stack) > 0) and (open_list[pos] == stack[len(stack) - 1]):
#                 stack.pop()
#             else:
#                 return False
#     if len(stack) == 0:
#         return True
#     else:
#         return False
