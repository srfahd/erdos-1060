# Erdős 1060 · Multiplicities of k σ(k)

[Proof](proof.md) · [Research log](RESEARCH.md) · [Submission record](SUBMISSION.md) · [Problem statement](https://www.erdosproblems.com/1060)

Fahd AfwAllah · Partial result for external review · 21 December 2026

How many positive integers $k$ can give the same number $n$ when multiplied by the sum of their divisors? Write $f(n)$ for this number. For example $f(336)=2$, from 12 and 14.

The note proves a uniform estimate

```math
 f(n)\le \exp\left((c+o(1))\frac{\log n}{\log\log n}\right).
```

| Targets | Previous coefficient found | Coefficient here |
| --- | ---: | ---: |
| All positive integers | [Gyulev](https://github.com/gyulev2718-arch/erdos1060/blob/main/powerful_divisor_fibers_paper.pdf) 0.363270… | 0.265 |
| Odd positive integers | [Osman](https://www.erdosproblems.com/forum/thread/1060) 0.181635… | 0.15346 |

The proof groups the exponents of $k$ using divisibility of $e+1$. It then uses a graph of divisibility constraints between different primes to improve the bound. Erdős asked whether the coefficient can tend to zero and suggested an even stronger polylogarithmic bound. Both questions remain open.

## Reproduction

Use Python 3.10 or later. No third-party packages are needed.

```sh
python3 check.py
python3 experiment.py
```

[check.py](check.py) certifies all numerical inequalities of the proof using exact rational arithmetic and a one-sided series bound for the exponential. [experiment.py](experiment.py) separately checks 655 local configurations and counts every nonempty fiber up to ten billion. The census is illustrative and is not used to deduce an asymptotic result.

## Disclosure

OpenAI Codex (GPT-6) and its research agents developed the proofs, searched for prior work and wrote the note and programs. Two separate GPT-6 agents reviewed the proof adversarially and checked the numerical inequalities independently. No human mathematical review or formal verification is claimed.
