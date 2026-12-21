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

The [discussion](https://www.erdosproblems.com/forum/thread/1060) records the squarefree injection, the reduction to powerful divisors and the odd-target variant. [Gyulev](https://github.com/gyulev2718-arch/erdos1060/blob/main/powerful_divisor_fibers_paper.pdf) uses the cutoff $k\le\sqrt n$ to give a coefficient about $0.3632703$. In the forum Osman gives half this coefficient for odd targets. See also the [July working report](https://erdosproblemaday.com/report/1060).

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

