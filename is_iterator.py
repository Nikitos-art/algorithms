


def is_iterator(iterable):
    if hasattr(iterable, '__iter__') and hasattr(iterable, '__next__'):
        return True
    else:
        return False

print(is_iterator([1, 2]))
