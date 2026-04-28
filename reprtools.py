

# def format_arguments(*args, **kwargs):
#     arg_str = [str(el) for el in args]
#     kwargs_str = []
#     for key, value in kwargs.items():
#         kwargs_str.append(key + '=' + '"' + value + '"' if isinstance(value, str) else key + '=' + str(value))
#     res = ", ".join(arg_str + kwargs_str)
#     return res
#################################################################################
def format_arguments(*args, **kwargs):
    arg_strings = (
        repr(a)
        for a in args
    )
    kwarg_strings = (
        f"{name}={value!r}"
        for name, value in kwargs.items()
    )
    return ", ".join([*arg_strings, *kwarg_strings])
#################################################################################
# print(format_arguments(1))

#print(format_arguments("hello"))
# print(format_arguments(1, 2, 3))
#print(format_arguments("expenses.csv", mode="wt", encoding="utf-8"))
print(format_arguments(n=1))
# >>> print(format_arguments(1, 2, 3))
# 1, 2, 3
#print(format_arguments("expenses.csv", mode="wt", encoding="utf-8"))
# 'expenses.csv', mode='wt', encoding='utf-8
########################################################
# def format_arguments(*args, **kwargs):
#     args_str = ", ".join(str(arg) for arg in args)
#     kwargs_str = ", ".join(f"{key}={value}" for key, value in kwargs.items())
#     if args_str and kwargs_str:
#         return f"{args_str}, {kwargs_str}"
#     else:
#         return args_str + kwargs_str