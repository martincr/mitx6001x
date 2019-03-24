def foo_one(n):
    """ Assume n is an int >= 0 """
    answer = 1.0
    while n > 1:
        answer *= n
        n -= 1
    return answer

# foo_one is linear. worst case asymptotic complexity: O(n)

def foo_two(n):
    """ Assume n is an int >= 0 """
    if n <= 1: 
        return 1.0
    else: 
        return n*foo_two(n-1)

# foo_two is recursive factorial.

n = 1
print(foo_one(n))
print(foo_two(n))

n = 10
print(foo_one(n))
print(foo_two(n))

n = 100
print(foo_one(n))
print(foo_two(n))

n = 1000
print(foo_one(n))
print(foo_two(n))