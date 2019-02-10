# Write a function called polysum that takes 2 arguments, n and s. This function should sum the area and square of the perimeter of the regular polygon. The function returns the sum, rounded to 4 decimal places.

def polysum(n, s):
    '''
    n is number of sides.
    s is the length of each side.
    '''
    import math
    from math import pi
    area = (0.25 * n * (s ** 2)) / math.tan(pi/n)
    perimeter = ((n*s)**2)

    return round(area + perimeter, 4)