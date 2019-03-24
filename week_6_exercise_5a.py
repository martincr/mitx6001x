def selSort(L):
    for i in range(len(L) - 1):
        minIndx = i
        minVal = L[i]
        j = i+1
        while j < len(L):
            if minVal > L[j]:
                minIndx = j
                minVal = L[j]
            j += 1
        if minIndx != i:
            temp = L[i]
            L[i] = L[minIndx]
            L[minIndx] = temp

def newSort(L):
    for i in range(len(L) - 1):
        j=i+1
        while j < len(L):
            if L[i] > L[j]:
                temp = L[i]
                L[i] = L[j]
                L[j] = temp
            j += 1

L = [2, 5, 7, 10, 15, 27, 35, 44]
print(selSort(L))
print(newSort(L))
print

L = [1, 2, 3, 4, 5, 6, 7, 8]
print(selSort(L))
print(newSort(L))
print

L = [10, 8, 9, 6, 7, 5, 4, 3, 1, 2]
print(selSort(L))
print(newSort(L))
print