def uniqueValues(aDict):
    '''
    aDict: a dictionary
    '''
    ans = []
    rev = {}
    toDel = []
    for key, value in aDict.items():
        if value not in rev:
            rev[value] = key
        elif value in rev:
            toDel.append(value)

    for item in toDel:
        try:
            del rev[item]
        except:
            pass

    for item in rev:
        ans.append(rev[item])
    
    return sorted(ans)


print(uniqueValues({1: 1, 2: 2, 3: 3}))

print(uniqueValues({1: 1, 2: 1, 3: 1}))

print(uniqueValues({1: 1}))