a = [1, 2, 3, 4, 0]
b = [3, 0, 2, 4, 1]
c = [3, 2, 4, 1, 5]

# print(a[c[a[b[0]]]])
print(a[c[a[b[3]]]])

def foo(L):
    val = L[0]
    while (True):
        val = L[val]

# print(foo(c))

num = 1
L = [5, 0, 2, 4, 6, 3, 1]
val = 0
for i in range(0, num):
    val = L[L[val]]

# print(val)

num = 6
L = [2, 0, 1, 5, 3, 4]
val = 0
for i in range(0, num):
    val = L[L[val]]

print(val)