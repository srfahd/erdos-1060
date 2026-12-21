# Bounding the number of solutions of k σ(k) = n

Fahd AfwAllah · 21 December 2026

AI-assisted research note for review. [Disclosure and reproducibility](README.md)

## 1. Statement

Write $\sigma(k)$ for the sum of all positive divisors of $k$, and $f(n)$ for the number of positive integral solutions of $k\sigma(k)=n$. All logarithms are natural.

**Theorem.** As $n$ tends to infinity,

```math
 f(n)\le\exp\left((0.265+o(1))\frac{\log n}{\log\log n}\right).
```

For odd $n$ we may replace $0.265$ by $0.15346$.

[Erdős problem 1060](https://www.erdosproblems.com/1060) asks whether the coefficient can tend to zero and also asks for a polylogarithmic bound. Both questions remain open here.

[Kominers](https://scottkom.com/assets/articles/Kominers_ksigmak.pdf) uses the squarefree injection to obtain the powerful-divisor bound. See also [Noppakaew and Pongsriiam, Theorem 12](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf) and the [discussion](https://www.erdosproblems.com/forum/thread/1060). [Gyulev](https://github.com/gyulev2718-arch/erdos1060/blob/main/powerful_divisor_fibers_paper.pdf) uses the cutoff $k\le\sqrt n$ to give a coefficient about $0.3632703$. In the forum Osman gives half this coefficient for odd targets. See also the [July working report](https://erdosproblemaday.com/report/1060).

We use divisibility of the **shifted** exponents of $k$ to define sets of choices containing at most one solution. A weighted sum over these sets gives a first bound. To improve it, we count how different primes constrain each other. Many disjoint constraints save weight in the first estimate. Few disjoint constraints make the solution easy to specify by a second encoding.

## 2. Injectivity on products of chains

For large $n$ set

```math
 X=\log n,\qquad y=X/(\log X)^3,\qquad L=X/\log y.
```

Then $L\sim\log n/\log\log n$. Write $r_p=v_p(n)$ and $e_p=v_p(k)$. Since $k\mid n$, we have $0\le e_p\le r_p$. Fix all $e_p$ for $p\le y$. This costs at most $(1+X/\log 2)^y=\exp(o(L))$ possibilities. Let $\mathcal F$ be the set of solutions for one such choice and $P$ the primes $p>y$ dividing $n$. We have

```math
 \sum_{p\in P}r_p\le L,\qquad
 \sum_{p\in P}e_p\le L/2,\qquad
 \sum_{p\in P}1/p=o(1).
 \tag{1}
```

The second bound uses $k^2\le n$. For the third, primes above $X$ contribute at most $L/X$. Between $y$ and $X$, partial summation with the elementary prime-counting bound $\pi(t)\ll t/\log t$ gives $O(1/\log X+\log(\log X/\log y))=o(1)$.

Call a set of exponents a chain if the numbers $e+1$ are totally ordered by divisibility. A box assigns one chain at every $p\in P$.

**Lemma.** For sufficiently large $n$ each box contains at most one member of $\mathcal F$.

Suppose two different solutions belong to it. Split the differing primes according to which solution has the larger exponent. On either side, with $a>b$ the two exponents at $p$, we have $b+1\mid a+1$ and hence

```math
 R_p=\frac{\sigma(p^a)}{\sigma(p^b)}
     =\frac{p^{a+1}-1}{p^{b+1}-1}\in\mathbb N,
 \qquad 1<\frac{R_p}{p^{a-b}}\le(1-1/p)^{-1}.
```

Let $U,V$ be the products of $p^{a-b}$ on the respective sides, and $B,C$ the products of the corresponding $R_p$. The equations give $UB=VC$. As $U,V$ are coprime, $B/V=C/U=t$ is an integer. Yet

```math
 1<t^2=\frac{BC}{UV}\le\prod_{p\in P}(1-1/p)^{-1}=1+o(1)
```

by (1), a contradiction.


## 3. Weighted chains

Use the following rational parameters. The second row applies only to odd $n$. Then every prime factor of $k$ is odd, and $\sigma(p^e)$ is odd only for even $e$. Thus we consider exponents divisible by $b$ in both rows.

| Case | $b$ | $x$ | $\alpha$ | $\beta$ | $\delta$ | $\rho$ | $K$ | Critical $r$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| General | 1 | .707107 | .094114 | .346574 | .01 | .02943 | 108 | 2, 4 |
| Odd | 2 | .572892 | .014229 | .278530 | .00017 | .000888 | 4400 | 6, 12 |

Set $\gamma=1/5$. We collect all numerical checks in Section 6.

At a prime with $r_p=r$, partition the positive allowed exponents $e\le r$ by the part of $e+1$ left after removing all factors $b+1$. Each class is a chain. Include 0 in **every** chain. Give a chain whose least positive exponent is $i$ weight $x^{i/b}$. If the total is below 1, add a singleton chain consisting of 0 with the missing weight. Write $Z_r$ for the resulting total.

A prime is critical if its $r_p$ is in the last column. Let $d_r$ be 0 for critical $r$ and $\delta$ otherwise. We use

```math
 Z_r\le \exp((\alpha-d_r)r).
 \tag{2}
```

An exponent is covered by all chains containing it. Its covering weight is at least $\exp(-\beta e)$ since $x\ge\exp(-b\beta)$. At a critical prime call a positive exponent exceptional if it is not the least positive member of its chain. The only possible exceptional exponent is 3 in the general row and 8 in the odd row. Such an exponent has coverage at least $\exp(-\beta e+\gamma)$, since the gap from its chain minimum is 2 or 6 respectively. At every critical prime the top exponent $r$ is alone among the positive members of its chain.

## 4. A saving from pairs of primes

On the critical primes draw a directed edge $p\to q$ for distinct $p,q$ whenever

```math
 q\mid\sigma(p^i)
```

for some least positive exponent $i$ of a chain at $p$. For the entire family fix one maximal matching ignoring directions, retaining one witnessing direction and one $i$ for each matched pair. Let $m$ be its size. Maximality means there are no edges between unmatched vertices.

For a matched $p\to q$ start with product weights for the two chains. Reduce the weight of the single pair consisting of the $i$-chain at $p$ and the top chain at $q$ by

```math
 D=\rho Z_{r_p} Z_{r_q}.
```

This is nonnegative reweighting, with new total $(1-\rho)Z_{r_p} Z_{r_q}$. We claim that every exponent pair arising in a solution retains at least the product of the coverage bounds in Section 3, including the exceptional bonuses.

For two positive exponents the reduced pair is impossible. Indeed $i+1\mid e_p+1$ implies $\sigma(p^i)\mid\sigma(p^{e_p})$. If $e_q=r_q$ then $q^{r_q+1}\mid k\sigma(k)$.

When one exponent is zero, the weight at that coordinate before reduction is its full total. For either order $r,s$ of two critical indices we have

```math
 \rho Z_r Z_s\le (Z_r-1)x^{s/b}.
 \tag{3}
```

Thus with zero at $r$ the remaining coverage is at least the original covering weight at the positive coordinate $s$, since that weight is at least $x^{s/b}$. With both exponents zero, (3) gives $Z_r Z_s-D\ge Z_s\ge1$.

Use these pair weights and the original single weights on all other primes, multiplying over disjoint blocks. Write $W$ for the sum of $r_p$ over noncritical primes in $P$, and $s(k)$ for the number of exceptional exponents at critical primes. By (1) the weight covering any solution $k$ is at least $\exp(-\beta L/2+\gamma s(k))$. No box covers two solutions. Summing and using (2) gives

```math
 \sum_{k\in\mathcal F}\exp(\gamma s(k))
 \le \exp\big((\alpha+\beta/2)L-\delta W\big)(1-\rho)^m .
 \tag{4}
```


## 5. Recovering the unmatched exponents

Specify the exponents on the noncritical primes of $P$ and on all matched endpoints. There are at most $2^W J^{2m}$ choices where $J=5$ in the general row and $J=7$ in the odd row, using $r+1\le 2^r$ and the even-exponent restriction for odd targets. Also specify the subset of unmatched primes carrying the exceptional exponent, which fixes the exponent there.

These data determine the solution. Indeed for any still unspecified $q$, all other unspecified primes $p$ have exponent zero or a chain minimum. None can contribute to the valuation at $q$ because there are no edges between unmatched vertices. Also $q\nmid\sigma(q^{e_q})$. Thus

```math
 e_q=r_q-\sum_{p\ \mathrm{specified}} v_q(\sigma(p^{e_p})),
```

including the fixed small primes in the sum. If some data are impossible they simply produce no solution.

As there are at most $L$ unmatched primes, summing over the subsets that record exceptions gives

```math
 \sum_{k\in\mathcal F}\exp(-K\gamma s(k))
 \le 2^W J^{2m}(1+\exp(-K\gamma))^L.
 \tag{5}
```

This only charges exceptions on unmatched vertices, an upper bound since the weight decreases with $s(k)$.

Hölder's inequality bounds $|\mathcal F|^{K+1}$ by the product of the left side of (4) raised to power $K$ and the left side of (5). The dependence on $W$ and $m$ drops out since

```math
 2\exp(-K\delta)\le1,\qquad J^2(1-\rho)^K\le1 .
 \tag{6}
```

Hence, with $c=0.265$ or $0.15346$ respectively,

```math
 |\mathcal F|\le \exp\left(
 L\frac{K(\alpha+\beta/2)+\exp(-K\gamma)}{K+1}
 \right)\le\exp(cL).
 \tag{7}
```

Sum over the $\exp(o(L))$ small-prime choices and apply the asymptotic for $L$ to conclude.

## 6. Reproducing the numerical inequalities

The [exact certificate](check.py) uses rational arithmetic. The following instructions also specify all its finite checks.

1. For each row check $x\exp(b\beta)\ge1$ and the two possible gaps used for the exceptional bonuses, via $\beta(e-i)\ge\gamma$.
2. Form the chains for $1\le r\le 30$ by stripping the factors $b+1$ from $e+1$. Sum the weights of their minima and take the maximum with 1 to check (2). For $r\ge31$ the total is at most $\max(1,x/(1-x))$, which is below $\exp(31(\alpha-\delta))$.
3. For each ordered pair of critical indices check (3) and $\rho Z_rZ_s\le x^{(r+s)/b}$. The latter ensures that even the least possible product weight of two positive chains covers the reduction. Check (6) and (7).

For nonnegative arguments use $\sum_{j=0}^{40}z^j/j!\le\exp(z)$ wherever a lower bound is needed. In (7) use $\exp(-K\gamma)<10^{-6}$ by the same lower bound at $z=K\gamma$. All displayed decimals in the parameter table are exact. No search through values of $n$ enters the proof.
