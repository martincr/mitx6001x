
"""
Assume s is a string of lower case characters.

Write a program that counts up the number of vowels contained in the string s. Valid vowels are: 'a', 'e', 'i', 'o', and 'u'. For example, if s = 'azcbobobegghakl', your program should print:

Number of vowels: 5
"""

c = 0
s = "azcbobobegghakl"
for i in range(len(s)):
    if s[i] == "a":
        c += 1
    elif s[i] == "e":
        c += 1
    elif s[i] == "i":
        c += 1
    elif s[i] == "o":
        c += 1
    elif s[i] == "u":
        c += 1
print(c)