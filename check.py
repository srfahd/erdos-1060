"""Exact arithmetic certificate for Sections 3 through 6 of proof.md."""

from fractions import Fraction as Q
from itertools import product


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def exp_lower(z):
    """Truncate the positive exponential series after degree 40."""
    z = Q(z)
    require(z >= 0, "negative series argument")
    term = total = Q(1)
    for j in range(1, 41):
        term *= z / j
        total += term
    return total


def chains(r, b):
    groups = {}
    for e in range(b, r + 1, b):
        u = e + 1
        while u % (b + 1) == 0:
            u //= b + 1
        groups.setdefault(u, []).append(e)
    return list(groups.values())


def verify(b, x, alpha, beta, delta, rho, K, critical, J, target):
    gamma = Q(1, 5)
    require(x * exp_lower(b * beta) >= 1, "coverage")
    require(0 < x < 1 and 0 < rho < 1 and alpha > delta > 0, "parameters")
    totals = {}
    special = set()
    for r in range(1, 31):
        groups = chains(r, b)
        Z = max(Q(1), sum(x ** (g[0] // b) for g in groups))
        totals[r] = Z
        rate = alpha if r in critical else alpha - delta
        require(Z <= exp_lower(rate * r), ("mass", r))
        if r not in critical:
            continue
        require([r] in groups, ("top", r))
        require(r // b + 1 <= J, ("alphabet", r))
        for g in groups:
            for e in g[1:]:
                special.add(e)
                require(beta * (e - g[0]) >= gamma, ("bonus", r, e))
    require(special == ({3} if b == 1 else {8}), "unique exception")
    require(max(1, x / (1 - x)) <= exp_lower(31 * (alpha - delta)), "tail")

    for r, s in product(critical, repeat=2):
        cut = rho * totals[r] * totals[s]
        require(cut <= x ** ((r + s) // b), ("nonnegative", r, s))
        require(cut <= (totals[r] - 1) * x ** (s // b), ("zero", r, s))

    require(exp_lower(K * delta) >= 2, "noncritical cost")
    require(J * J * (1 - rho) ** K <= 1, "matching cost")
    require(exp_lower(K * gamma) > 10**6, "unmatched exceptions")
    bound = (K * (alpha + beta / 2) + Q(1, 10**6)) / (K + 1)
    require(bound < target, "exponent")
    print(f"b = {b}, exact upper coefficient {bound} < {target}")


if __name__ == "__main__":
    verify(1, Q(".707107"), Q(".094114"), Q(".346574"), Q(".01"),
           Q(".02943"), 108, (2, 4), 5, Q(".265"))
    verify(2, Q(".572892"), Q(".014229"), Q(".278530"), Q(".00017"),
           Q(".000888"), 4400, (6, 12), 7, Q(".15346"))
