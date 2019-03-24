def program1(L):
    multiples = []
    for x in L:
        for y in L:
            multiples.append(x*y)
    return multiples

print(program1([1]))
print(program1([1,2,3]))
print(program1([1,2,3,4,5,6]))

def program2(L):
    squares = []
    for x in L:
        for y in L:
            if x == y:
                squares.append(x*y)
    return squares


print(program2([1]))
print(program2([1,2,3]))
print(program2([1,2,3,4,5,6]))


def program3(L1, L2):
    intersection = []
    for elt in L1:
        if elt in L2:
            intersection.append(elt)
    return intersection

# print(program3([1,2][3,4]))
# print(program3([1,2,3]))
# print(program3([1,2,3,4,5,6]))