
"""
Assume s is a string of lower case characters.

Write a program that prints the number of times the string 'bob' occurs in s. For example, if s = 'azcbobobegghakl', then your program should print

Number of times bob occurs is: 2
"""

s = "azcbobobegghakl"
count = 0
i = 0
j = 0
k = 3
for i in s:
    x = s[j:k]
    if x == "bob":
        count += 1
    j += 1
    k += 1
print(count)