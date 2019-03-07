"""
def genPrimes():
    prime = 1
    while True:
        if (prime / ((prime ** 2) + 2)) % 2:
            yield prime
        prime += 1

test = genPrimes()
for n in test():
    print(n)
"""

def genPrimes():
    n = 2
    primes = set()
    while True:
        for p in primes:
            if n % p == 0:
                break
        else:
            primes.add(n)
            yield n
        n += 1

primeGenerator = genPrimes()
primeGenerator.next()