# Jerry Gu ncq9fn
import math
import random
from math import sqrt, lcm, gcd


def isPrime(n_PARAM):
    if n_PARAM <= 1:
        return False

    for i in range(2, int(sqrt(n_PARAM)) + 1):
        if n_PARAM % i == 0:
            return False
    return True


# get random values
p = 0
q = 0
while not isPrime(p):
    p = random.randint(1, 10000)
while not isPrime(q):
    q = random.randint(1, 10000)

# test code
# p = 3011
# q = 1009
print("p:", p)
print("q:", q)

n = p * q
phi = lcm(p - 1, q - 1)

e = 2
while math.gcd(e, phi) != 1:
    e += 1
print("e:", e)

d = 2
while (d * e) % phi != 1:
    d += 1
print("d:", d)

message = str(input("Please input a message: "))
# message = "this is a test"
print(message)

# encrypt
if message.isnumeric():
    numeric = True
    ciphertext = (int(message) ** e) % n
else:
    numeric = False
    ciphertext = []
    for char in message:
        ciphertext.append((ord(char) ** e) % n)

print("Encrypted message:", ciphertext)

# decrypt
if numeric:
    print("Decrypted message:", (ciphertext ** d) % n)
else:
    decrypted = ""
    for num in ciphertext:
        decrypted += str(chr((num ** d) % n))
    print("Decrypted message:", decrypted)
