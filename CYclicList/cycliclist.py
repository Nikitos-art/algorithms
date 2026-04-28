

class CyclicList(list):
    def __init__(self, iterable):
        self.iterable = iter(iterable)

    def __iter__(self):
        pass

my_list = CyclicList([1, 2, 3])
for i, n in enumerate(my_list):
    print(n)
    if i > 8:
        break


# >> > my_list = CyclicList([1, 2, 3])
# >> > for i, n in enumerate(my_list):
#     ...
#     print(n)
# ...
# if i > 8:
#     ...
#     break