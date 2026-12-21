# Erdős 1060 · Research log

## 2026-12-21

[Problem](https://www.erdosproblems.com/1060) · [Tracker](https://erdosproblemaday.com/problem/1060) · [Community data](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1060.lean)

For f(n) the number of positive integers k satisfying k σ(k) = n, Erdős asks whether log f(n) = o(log n / log log n) on nonempty fibers, and even whether the multiplicities are polylogarithmic. The target is a uniform bound, so a census cannot suffice.

The [July working report](https://erdosproblemaday.com/report/1060) and [discussion](https://www.erdosproblems.com/forum/thread/1060) record the squarefree injection, the reduction to powerful divisors and the Rankin cutoff k < √n. [Gyulev](https://github.com/gyulev2718-arch/erdos1060/blob/main/powerful_divisor_fibers_paper.pdf) obtains a constant about 0.3632703 in the exponent. Osman gives half of this for odd n in the forum.

The first new observation is to group exponents e into chains under divisibility of e+1 and prove injectivity inside each product of chains after fixing small primes. Counting these chains directly still pays for many large exponents. A weighted covering instead uses the cutoff on k. The main obstacle to a full result is that 1 and 2, for example, are incomparable in this order.

Next step: use the actual prime interactions in σ(p^e) to improve on independent chains. If there are many disjoint interactions, delete mass from impossible assignments. If there are few, knowledge of the incident exponents fixes many other exponents. Combine the two bounds and check the endpoints and numerical constants independently.
