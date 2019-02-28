def satisfiesF(L):
    """
    Assumes L is a list of strings
    Assume function f is already defined for you and it maps a string to a Boolean
    Mutates L such that it contains all of the strings, s, originally in L such
            that f(s) returns True, and no other elements. Remaining elements in L
            should be in the same order.
    Returns the length of L after mutation
    """
    # Your function implementation here

    # Create a copy of L to iterate over
    newList = L[:]

    # Iterate over the copy of the list newList, make any changes to L
    for i in newList:
        if f(i)==False:
            L.remove(i)
    # Debug statement, comment out before submitting
    # print L
    return len(L)

# Calling run_satisfiesF(), leave in when submitting
# run_satisfiesF(L, satisfiesF)


# For testing only, remove before submitting
def f(s):
    return 'a' in s

# Testing values, comment out before submitting
L = ['a', 'b', 'a']
print(satisfiesF(L))
print(L)
