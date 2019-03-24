def search(L, e):
    for i in range(len(L)):
        if L[i] == e:
            return True
        if L[i] > e:
            return False
    return False

def search3(L, e):
    if L[0] == e:
        return True
    elif L[0] > e:
        return False
    else:
        return search3(L[1:], e)

print(search([2, 5, 7, 10, 15, 27, 35, 44], 35))
print(search3([2, 5, 7, 10, 15, 27, 35, 44], 35))
print

# Search for a number not in list
print(search([2, 5, 7, 10, 15, 27, 35, 44], 3))
print(search3([2, 5, 7, 10, 15, 27, 35, 44], 3))
print

# Search for a number in an empty list
# print(search([], 5))
# print(search3([], 5))
# print

# Search for a number in a single element list
print(search([5], 5))
print(search3([5], 5))