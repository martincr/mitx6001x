def fourthPower(x):
    '''
    x: int or float.
    '''
    # Your code here
    def square(x):
        '''
        x: int or float.
        '''
        # Your code here
        return x ** 2
    return square(square(x))