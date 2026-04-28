### Step 1 count the number of floors
### Step 2

def sierpinski(n):
    triangle = ""
    for i in range(n*2):
        triangle += "L"
    return triangle


print(sierpinski(5))