"""
Write a Python function that returns a list of keys in aDict that map to integer values that are unique (i.e. values appear exactly once in aDict). The list of keys you return should be sorted in increasing order. (If aDict does not contain any unique values, you should return an empty list.)

This function takes in a dictionary and returns a list.
"""

def uniqueValues(aDict):
    '''
    aDict: a dictionary
    '''
    # Your code here
    # values = aDict.values()

    unique_list = []

    # set uniqList to all values from aDict
    for theKey, theValue in aDict.items():
        unique_list.append(theValue)
    #print(unique_list)

    # Remove duplicates from uniqList
    unique_list = list(set(unique_list))
    #print(unique_list)
    
    for theKey, theValue in aDict.items():
        #print(theValue)
        if theValue in unique_list:
            #print("In if")
            # if key theValue exists in countDict, increment it's value
            unique_list.remove(theValue)
            #print(unique_list)
        else:
            #print("In else")
            # Otherwise, add theValue to countDict with value of 1
            unique_list.append(theValue)
            #print(unique_list)

    if unique_list.len() == 1:
        pass
    
    return sorted(unique_list)





# Program should Return []
aDict = {1: 1, 2: 1, 3: 1}

# Remove before submitting
print(uniqueValues(aDict))

# Program should Return [1, 2, 3]
# aDict = {1: 1}

# Remove before submitting
# print(uniqueValues(aDict))

# Program should Return [1, 2, 3]
aDict = {1: 1, 2: 2, 3: 3}

# Remove before submitting
print(uniqueValues(aDict))

# [0, 1, 2, 3, 5, 6, 7, 9, 10]
aDict = {0: 9, 1: 1, 2: 7, 3: 3, 5: 2, 6: 5, 7: 8, 9: 10, 10: 0}

# Remove before submitting
print(uniqueValues(aDict))