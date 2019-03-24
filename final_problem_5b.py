"""
You are given a dictionary aDict that maps integer keys to integer values. Write a Python function that returns a list of keys in aDict that map to dictionary values that appear exactly once in aDict.

- This function takes in a dictionary and returns a list.
- Return the list of keys in increasing order.
- If aDict does not contain any values appearing exactly once, return an empty list.
- If aDict is empty, return an empty list.
"""

def uniqueValues(aDict):
    '''
    aDict: a dictionary
    returns: a sorted list of keys that map to unique aDict values, empty list if none
    '''
    if not aDict:
        return [] # list
    countMap = {} # dict
    for v in aDict.values():
        countMap[v] = countMap.get(v,0) + 1
        #print(countMap[v])
    uni = [ k for k, v in aDict.items() if countMap[v] == 1] # list comprehension
    uni.sort() # FTW!
    return(uni)

a = {1: 1, 3: 2, 6: 0, 7: 0, 8: 4, 10: 0}
print(uniqueValues(a))


a = {1: 1, 2: 1, 3: 1}
print(uniqueValues(a))

a = {}
print(uniqueValues(a))