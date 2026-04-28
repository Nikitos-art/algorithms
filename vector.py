
class Vector:

    __slots__ = ('x', 'y', 'z')

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __iter__(self):
        return iter((self.x, self.y, self.z))

    def __eq__(self, other):
        return (self.x, self.y, self.z) == (other.x, other.y, other.z)

    def __add__(self, other):
        if isinstance(other, tuple):
            raise TypeError
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        if isinstance(other, tuple):
            raise TypeError
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        if isinstance(other, str):
            raise TypeError
        return Vector(self.x * other, self.y * other, self.z * other)

    def __rmul__(self, other):
        if isinstance(other, str):
            raise TypeError
        return Vector(self.x * other, self.y * other, self.z * other)

    def __truediv__(self, other):
        if isinstance(other, str):
            raise TypeError
        return Vector(self.x / other, self.y / other, self.z / other)


print(Vector(1, 2, 3) / 2 == Vector(0.5, 1, 1.5))
#True
#print(3 * Vector(1, 2, 3))
#print(3 * Vector(1, 2, 3) == Vector(3, 6, 9))
#True
#print(Vector(1, 2, 3) * 2 == Vector(2, 4, 6))
#True
#print(Vector(1, 2, 3) / 2 == Vector(0.5, 1, 1.5))
#True


#print(Vector(1, 2, 3) + Vector(4, 5, 6) == Vector(5, 7, 9))
#True
# print(Vector(5, 7, 9) - Vector(3, 1, 2) == Vector(2, 6, 7))
#True
#v = Vector(1, 2, 3)
#x, y, z = v
#print(x, y, z)
##1 2 3
#print(v == Vector(1, 2, 4))
##False
#print(v == Vector(1, 2, 3))
##True