def program1(x):
    total = 0
    for i in range(1000):
        total += i

    while x > 0:
        x -= 1
        total += x

    return total


print(program1(1))
print(program1(10))
print(program1(50))
print(program1(100))
print(program1(500))
print(program1(1000))

print((10+10) ** 5)
print("end")


def program2(x):
    total = 0
    for i in range(1000):
        total = i

    while x > 0:
        x = x//2
        total += x

    return total


print(program2(1))
print(program2(10))
print(program2(50))
print(program2(100))
print(program2(500))
print(program2(1000))
print("end")


def program3(L):
    totalSum = 0
    highestFound = None
    for x in L:
        totalSum += x

    for x in L:
        if highestFound == None:
            highestFound = x
        elif x > highestFound:
            highestFound = x

    return (totalSum, highestFound)