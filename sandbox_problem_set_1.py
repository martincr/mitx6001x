s = 'azcbobobegghakl'

i = 0
for c in s:
    if c in set('aeiou'):
        i += 1
print("Number of vowels:", i)