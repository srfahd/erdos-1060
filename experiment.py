"""Direct census and independent finite tests. These do not prove asymptotics."""

from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction as Q
from math import isqrt, prod


def local_test(b, x, rho):
    # Construct only the critical chains, directly from the lists in the proof.
    if b == 1:
        family = {2: ((1,), (2,)), 4: ((1, 3), (2,), (4,))}
    else:
        family = {6: ((2,), (4,), (6,)), 12: ((2, 8), (4,), (6,), (10,), (12,))}
    count = 0
    for r, s in product(family, repeat=2):
        pairs = [(g, h, x ** ((g[0]+h[0]) // b))
                 for g, h in product(family[r], family[s])]
        cut = rho * sum(w for _, _, w in pairs)
        for group in family[r]:
            for a, d in product(range(0, r+1, b), range(0, s+1, b)):
                if a in group and d == s:
                    continue
                total = sum(w - (cut if g == group and s in h else 0)
                            for g, h, w in pairs
                            if (not a or a in g) and (not d or d in h))
                bonus = sum(e == (3 if b == 1 else 8) for e in (a, d))
                # Test even the larger rational bonus (5/4)^bonus.
                if total < x ** ((a+d) // b) * Q(5, 4) ** bonus:
                    raise ArithmeticError((r, s, group, a, d))
                count += 1
    print(f"Critical pair tests for b = {b}: {count}")


def factors(k):
    out = Counter()
    d = 2
    while d*d <= k:
        while k % d == 0:
            k //= d
            out[d] += 1
        d += 1
    if k > 1:
        out[k] = 1
    return out


def census(limit):
    m = isqrt(limit)
    sigma = [0] * (m + 1)
    for d in range(1, m + 1):
        for k in range(d, m + 1, d):
            sigma[k] += d
    preimages = defaultdict(list)
    for k in range(1, m + 1):
        n = k * sigma[k]
        if n <= limit:
            preimages[n].append(k)
    hist = Counter(map(len, preimages.values()))
    print(f"Nonempty fibers up to {limit}, by size:", sorted(hist.items()))
    print("Maximum odd multiplicity:", max(len(v) for n, v in preimages.items() if n % 2))
    print("First collision:", min((n, v) for n, v in preimages.items() if len(v) > 1))

    # Test the lemma only where its explicit product upper bound is below 4.
    tested = 0
    for values in preimages.values():
        for u, v in combinations(values, 2):
            a, d = factors(u), factors(v)
            diff = [p for p in set(a) | set(d) if a[p] != d[p]]
            if prod(Q(p, p-1) for p in diff) >= 4:
                continue
            if all((max(a[p], d[p])+1) % (min(a[p], d[p])+1) == 0 for p in diff):
                raise ArithmeticError((u, v))
            tested += 1
    print("Collision pairs with explicit product below 4:", tested)


if __name__ == "__main__":
    local_test(1, Q(".707107"), Q(".02943"))
    local_test(2, Q(".572892"), Q(".000888"))
    census(10**10)
