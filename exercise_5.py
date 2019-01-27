"""
num = 5
if num > 2:
    print(num)
    num -= 1
print(num)
"""

num = 10
for num in range(5):
    print(num)
print(num)

print("two!")
divisor = 2
for num in range(0, 10, 2):
    print(num/divisor)
print("two end!")

for variable in range(20):
    if variable % 4 == 0:
        print(variable)
    if variable % 16 == 0:
        print('Foo!')


for letter in 'hola':
    print(letter)


count = 0
for letter in 'Snow!':
    print('Letter # ' + str(count) + ' is ' + str(letter))
    count += 1
    break
print(count)