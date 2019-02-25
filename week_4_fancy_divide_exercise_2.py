"""
def fancy_divide(numbers,index):
    try:
        denom = numbers[index]
        for i in range(len(numbers)):
            numbers[i] /= denom
    except IndexError:
        print("-1")
    else:
        print("1")
    finally:
        print("0")

print('1: ', fancy_divide([0, 2, 4], 1))
print('2: ', fancy_divide([0, 2, 4], 4))
print('3: ', fancy_divide([0, 2, 4], 0))
"""


def fancy_divide(numbers, index):
    try:
        denom = numbers[index]
        for i in range(len(numbers)):
            numbers[i] /= denom
    except IndexError:
        fancy_divide(numbers, len(numbers) - 1)
    except ZeroDivisionError:
        print("-2")
    else:
        print("1")
    finally:
        print("0")

print('2 1: ', fancy_divide([0, 2, 4], 1))
print('2 2: ', fancy_divide([0, 2, 4], 4))
print('2 3: ', fancy_divide([0, 2, 4], 0))

"""
def fancy_divide(numbers, index):
    try:
        try:
            denom = numbers[index]
            for i in range(len(numbers)):
                numbers[i] /= denom
        except IndexError:
            fancy_divide(numbers, len(numbers) - 1)
        else:
            print("1")
        finally:
            print("0")
    except ZeroDivisionError:
        print("-2")

print('3 1: ', fancy_divide([0, 2, 4], 1))
print('3 2: ', fancy_divide([0, 2, 4], 4))
print('3 3: ', fancy_divide([0, 2, 4], 0))
"""