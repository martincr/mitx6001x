def recurPower(base, exp):
    '''
    base: int or float.
    exp: int >= 0
 
    returns: int or float, base^exp
    '''
    # Your code here
    if exp == 0:
        return 1
    else:
        return base * recurPower(base, exp-1)


    # base case - smallest value of exp

    # Recall that exp will be an integer greater than or equal to zero - 
    # so, the smallest value of exp is zero.
    # What is the value of base^exp when exp equals zero, for any value of base? 1^0 = 1