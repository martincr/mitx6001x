def uniqueValues(aDict):
    return [key for key in aDict.keys() if aDict.values().count(aDict[key]) == 1].sort()


a = {1: 1, 3: 2, 6: 0, 7: 0, 8: 4, 10: 0}
print(uniqueValues(a))


a = {1: 1, 2: 1, 3: 1}
print(uniqueValues(a))