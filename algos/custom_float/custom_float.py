class CustomFloat(float):
    def __str__(self):
        return str(super().__str__()).replace('.', ',')


# Example usage:
x = CustomFloat(3.14159)
print(x)  # This will print: 3,14159