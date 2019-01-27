# print 2
# prints 4
# prints 6
# prints 8
# prints 10
# prints Goodbye!

i = 2
while i < 11:
    print(i)
    i += 2
print("Goodbye!")


# prints Hello!
# prints 10
# prints 8
# prints 6
# prints 4
# prints 2

print("Hello!")
i = 10
while i > 1:
    print(i)
    i -= 2


# 3. Write a while loop that sums the values 1 through end, inclusive. end is a variable that we define for you. So, for example, if we define end to be 6, your code should print out the result:

i = 0
x = 0
end = 6
while i < end:
    i = i + 1
    x = x + i
print(i)
print(x)