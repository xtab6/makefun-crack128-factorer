"""Factor up to 128 integers below 2^62 into primes, fast.

Strategy per number:
  1. Strip small prime factors (primes below 1000) with primorial-gcd
     chunks: one C-level gcd per chunk instead of a Python loop of mods,
     and individual division only for chunks that actually share a factor.
  2. A perfect-square check (math.isqrt) so prime squares never reach rho.
  3. Deterministic Miller-Rabin for n < 2^64 (the known seven-base set).
  4. Pollard-Brent rho with batched gcd for what is left, with a
     deterministic polynomial sequence so output bytes are stable.

Reads the single /input/<id>.in file (MAKEFUN_INPUT_DIR overrides the
directory for the kit's process driver) and writes /output/<id>.out.
"""

import os
from math import gcd, isqrt

# Primes below 1000, grouped into chunks whose product stays below 2^512
# (three chunks; one C-level gcd against a 512-bit product is cheaper than
# many gcds against machine-sized ones).  Each chunk is (product, primes).
# gcd(n, product) > 1 iff n has a prime factor from that chunk.
def _chunks():
    limit = 1000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(limit) if sieve[i]]
    chunks = []
    product = 1
    group = []
    for p in primes:
        if product.bit_length() + p.bit_length() > 512 and group:
            chunks.append((product, tuple(group)))
            product = 1
            group = []
        product *= p
        group.append(p)
    if group:
        chunks.append((product, tuple(group)))
    return tuple(chunks)


_CHUNKS = _chunks()

# Deterministic for n < 2^64.
_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (n odd, no small factors)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    """Pollard-Brent: return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 128:
                    step = 128
                for _ in range(step):
                    y = (y * y + c) % n
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k += step
            r <<= 1
        if g == n:
            # Backtrack one step at a time to isolate the factor.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def _factor_into(n, out):
    """Append the prime factors of n (> 1, no factor below 1000) to out."""
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if m < 1000000:
            # No factor below 1000 survives trial division, so a composite
            # here would need a factor at most sqrt(m) < 1000: impossible.
            out.append(m)
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        if _is_prime(m):
            out.append(m)
            continue
        d = _rho(m)
        stack.append(d)
        stack.append(m // d)


def factor(n):
    """All prime factors of n in non-decreasing order."""
    out = []
    for product, primes in _CHUNKS:
        if n == 1:
            break
        if gcd(n, product) > 1:
            for p in primes:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    break
    if n > 1:
        _factor_into(n, out)
        out.sort()
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    count = int(data[0])
    cache = {}
    lines = []
    for token in data[1:1 + count]:
        x = int(token)
        line = cache.get(x)
        if line is None:
            line = " ".join(map(str, factor(x)))
            cache[x] = line
        lines.append(line)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines))
        fh.write("\n")


if __name__ == "__main__":
    main()
