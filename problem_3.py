def myLog(x, b):
    '''
    x: a positive integer
    b: a positive integer; b >= 2
    returns: log_b(x), or, the logarithm of x relative to a base b.
    '''
    
    exp = 2
    result = 0
    if x > b:
        while result <= x:
            result = b ** exp
            exp += 1
        return exp - 2
    else:
        return 0

print(myLog(16,22))
print(myLog(22,16))
print(myLog(16,2))