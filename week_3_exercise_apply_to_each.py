def applyToEach(L, f):
    for i in range(len(L)):
        L[i] = f(L[i])

testList = [1, -4, 8, -9]

print(testList)

def absolute(a):
    return abs(a)

print(applyToEach(testList, absolute))

def increase(a):
    a = a + 1
    return a

# [2, -3, 9, -8]
print(applyToEach(testList, increase))


def root(a):
    a = abs(a)
    return a * a

print(applyToEach(testList, root))