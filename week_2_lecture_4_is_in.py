def isIn(char, aStr):
    '''
    char: a single character
    aStr: an alphabetized string
    
    returns: True if char is in aStr; False otherwise
    '''
    # Your code here

    # Work out the length of aStr
    middle = len(aStr)//2
    # print(length)
    # print(middle)

    # 1. Base case: Test the middle character of a string. If they are the same, we are done.
    # print(aStr[middle])

    # What happens when the string is empty?
    if len(aStr) == 0:
        return False

    # What happens when the string doesn't contain the character?
    if aStr.find(char) == -1:
        return False

    # What happens when the test character equals the middle character?
    if char == aStr[middle]:
        # print('Found')
        return True
    elif aStr[middle] == 0:
        # print('Empty string')
        return False
    # 2. Recursion: What happens when the test character is smaller than the middle character?
    elif char < aStr[middle]:
        return isIn(char, aStr[:middle])
    # 3. Recursion: What happens when it is larger?
    elif char > aStr[middle]:
        return isIn(char, aStr[middle:])


isIn("g","xyzabcdef")


# First, test the middle character of a string against the character you're looking for (the "test character"). If they are the same, we are done - we've found the character we're looking for!

# If they're not the same, check if the test character is "smaller" than the middle character. If so, we need only consider the lower half of the string; otherwise, we only consider the upper half of the string. (Note that you can compare characters using Python's < function.)

# Implement the function isIn(char, aStr) which implements the above idea recursively to test if char is in aStr. char will be a single character and aStr will be a string that is in alphabetical order. The function should return a boolean value.

# Note: In programming there are many ways to solve a problem. For your code to check correctly here, though, you must write your recursive function such that you make a recursive call directly to the function isIn. Thank you for understanding.