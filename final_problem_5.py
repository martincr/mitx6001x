def uniqueValues(aDict):
    # initialize a list, uniqList
    uniqList = []

    # set uniqList to all values from aDict
    for theKey, theValue in aDict.items():
        uniqList.append(theValue)
    #print uniqList

    # Remove duplicates from uniqList
    uniqList = list(set(uniqList))
    #print uniqList

    for theKey, theValue in aDict.items():
        #print theValue
        if theValue in uniqList:
            # print("In if")
            # if key theValue exists in countDict, increment it's value
            uniqList.remove(theValue)
            #print uniqList
        else:
            # print("In else")
            # Otherwise, add theValue to countDict with value of 1
            uniqList.append(theValue)
            #print uniqList

    # countDict contains the values that appear only once
    #print uniqList

    # create a list that contains the associated keys for the values
    # for key, value in countDict.items():
    #     if value == 1:
    #         uniqList.append(key)

    # sort the list
    uniqList.sort()
    # print uniqList

    return uniqList

a = {1: 1, 3: 2, 6: 0, 7: 0, 8: 4, 10: 0}
print(uniqueValues(a))


a = {1: 1, 2: 1, 3: 1}
print(uniqueValues(a))