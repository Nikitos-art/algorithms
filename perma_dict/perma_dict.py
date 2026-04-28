from collections.abc import MutableMapping


class PermaDict(MutableMapping):
    def __init__(self, mapping=None, *, silent=False, **kwargs):
        if mapping is None:
            mapping = {}
        self.mapping = mapping
        self.silent = silent
        self.kwargs = kwargs

    def __getitem__(self, item):
        return self.mapping[item]

    def __setitem__(self, key, value):
        if key in self.mapping:
            if self.silent is True:
                return
            else:
                raise KeyError
        self.mapping[key] = value
        return value

    def force_set(self, key, value):
        self.mapping[key] = value

    def __delitem__(self, key):
        del self.mapping[key]

    def __iter__(self):
        return iter(self.mapping)

    def __len__(self):
        return len(self.mapping)

    def __repr__(self):
        if not self.kwargs:
            return f"{self.mapping}"
        else:
            return f"{self.kwargs}"


e = PermaDict(silent=True, not_silent=False, super_silent=True)
print(e)

# locations = PermaDict({'David': "Boston"}, silent=True)
# locations['David'] = "Amsterdam"
# locations['Asheesh'] = "Boston"
# print(locations)
#{'David': 'Boston', 'Asheesh': 'Boston'}


# d = PermaDict()
# d[4] = "the number four"
# print(d)
# d[4] = "the number 4"
# print(d)


# locations = PermaDict({'David': "Boston"})
# locations.force_set('David', "Amsterdam")
# locations.force_set('Asheesh', "Boston")
# locations.force_set('Asheesh', "San Francisco")
# print(locations)
#{'David': 'Amsterdam', 'Asheesh': 'San Francisco'}

# locations = PermaDict({'Trey': "San Diego", 'Al': "San Francisco"})
# locations['Harry'] = "London"
# locations.update({'Russell': "Perth", 'Katie': "Sydney"})
# print(locations['Trey'])
# 'San Diego'
# print(locations['Al'])
# print(locations['Harry'])
# print(locations)