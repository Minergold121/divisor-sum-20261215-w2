import os
from math import gcd

SMALL = []
for _n in range(2, 1000):
    if all(_n % _p for _p in SMALL if _p * _p <= _n):
        SMALL.append(_n)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, g, m = 2, 1, 1, 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def sigma(n):
    fac = {}
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
        else:
            d = rho(m)
            stack += [d, m // d]
    out = 1
    for p, e in fac.items():
        out *= (p ** (e + 1) - 1) // (p - 1)
    return out


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(f for f in os.listdir(idir) if f.endswith(".in"))
    cache = {}
    for name in names:
        with open(os.path.join(idir, name)) as f:
            data = f.read().split()
        xs = [int(v) for v in data[1:1 + int(data[0])]]
        lines = []
        for x in xs:
            if x not in cache:
                cache[x] = sigma(x)
            lines.append(str(cache[x]))
        os.makedirs(odir, exist_ok=True)
        with open(os.path.join(odir, name[:-3] + ".out"), "w") as f:
            f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
