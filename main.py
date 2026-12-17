import os
from math import gcd, isqrt, prod

TRIAL_LIMIT = 10000


def small_primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytes(len(sieve[i * i::i]))
    return [i for i in range(2, limit + 1) if sieve[i]]


PRIMES = small_primes(TRIAL_LIMIT)
BLOCK = 200
BLOCKS = [(prod(PRIMES[i:i + BLOCK]), PRIMES[i:i + BLOCK]) for i in range(0, len(PRIMES), BLOCK)]
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 2
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    for product, primes in BLOCKS:
        if gcd(n, product) == 1:
            continue
        for p in primes:
            if p * p > n:
                out.append(n)
                return
            if n % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    return
    if is_prime(n):
        out.append(n)
        return
    root = isqrt(n)
    if root * root == n:
        factor(root, out)
        factor(root, out)
        return
    d = brent(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    fs = []
    factor(n, fs)
    fs.sort()
    total = 1
    i = 0
    m = len(fs)
    while i < m:
        p = fs[i]
        e = 1
        i += 1
        while i < m and fs[i] == p:
            e += 1
            i += 1
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = '/input'
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read().split()
    cache = {}
    out = []
    for tok in data[1:]:
        x = int(tok)
        if x < 2:
            continue
        got = cache.get(x)
        if got is None:
            got = sigma(x)
            cache[x] = got
        out.append(got)
    target = os.path.join('/output', name[:-3] + '.out' if name.endswith('.in') else name + '.out')
    with open(target, 'w') as f:
        f.write('\n'.join(map(str, out)))
        if out:
            f.write('\n')


main()
