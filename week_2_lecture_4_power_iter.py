def iterPower(base, exp):
    '''
    base: int or float.
    exp: int >= 0
 
    returns: int or float, base^exp
    '''
    # Your code here
    res = 1
    i = 0
    while i < exp:
        res = base * res
        i += 1
    return res