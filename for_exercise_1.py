# 1. Convert the following code into code that uses a for loop.

# prints 2
# prints 4
# prints 6
# prints 8
# prints 10
# prints "Goodbye!"

"""
count = [2, 4, 6, 8, 10]
for number in count:
    print(number)
print("Goodbye!")


print("Hello!")
count = [10, 8, 6, 4, 2]
for number in count:
    print(number)
"""

# 3. Write a for loop that sums the values 1 through end, inclusive. end is a variable that we define for you. So, for example, if we define end to be 6, your code should print out the result:

i = 0
x = 0
end = 6
for i in range(end):
    i = i + 1
    x = x + i
print(x)