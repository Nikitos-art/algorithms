import math


class Vector:
    def __init__(self, components: list):
        if not isinstance(components, list):
            raise TypeError("Expected a list for 'components'")
        self.components = components

    def __str__(self):
        components_str = ','.join(map(str, self.components))
        return f"({components_str})"

    def __add__(self, other):
        if len(self.components) != len(other.components):
            raise TypeError("Vectors must be equal length.")
        new_components = [x + y for x, y in zip(self.components, other.components)]
        return Vector(new_components)

    def add(self, other):
        return self.__add__(other)

    def subtract(self, other):
        if len(self.components) != len(other.components):
            raise TypeError("Vectors must be equal length.")
        subtracted = [x - y for x, y in zip(self.components, other.components)]
        return Vector(subtracted)

    def dot(self, other):
        if len(self.components) != len(other.components):
            raise TypeError("Vectors must be equal length.")
        multiplied = sum([x * y for x, y in zip(self.components, other.components)])
        return multiplied

    def norm(self):
        new_components = math.sqrt(sum([component**2 for component in self.components]))
        return new_components

    def equals(self, other):
        if self.components == other.components:
            return True
        else:
            return False
