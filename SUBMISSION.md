# Submission record

Erdős Problem a Day acknowledged receipt of the [problem 1060](https://erdosproblemaday.com/problem/1060) submission on 21 December 2026 under reference **28hjhr**. At the time of submission the item was in the queue. The [prospective publication page](https://erdosproblemaday.com/submission/28hjhr) may be unavailable until the site publishes a verdict.

The category was partial result. The submitting name was Fahd AfwAllah. Consent to publish was given. The contact email is omitted here.

## Links sent

* [proof.md](https://github.com/srfahd/erdos-1060/blob/ea0895487be24dd7fa90a4bc8e98a80681dd3e9e/proof.md)
* [check.py](https://github.com/srfahd/erdos-1060/blob/ea0895487be24dd7fa90a4bc8e98a80681dd3e9e/check.py)
* [experiment.py](https://github.com/srfahd/erdos-1060/blob/ea0895487be24dd7fa90a4bc8e98a80681dd3e9e/experiment.py)

## Write-up as sent

Partial result for Erdős problem 1060. For the number f(n) of positive integers k satisfying k σ(k) = n, the note proves

f(n) ≤ exp((c+o(1)) log n / log log n),

with c = 0.265 for all n and c = 0.15346 for odd n. The comparisons found were Gyulev's 0.363270322648… and Osman's 0.1816351613… for odd targets, both linked in the write-up.

After fixing the small-prime exponents, the argument proves injectivity on products of chains for the divisibility order on e+1. A weighted chain cover uses k ≤ √n. On a maximal matching of prime interactions q | σ(p^i), one can remove some weight from forbidden assignments while preserving coverage even at zero. In a second encoding the exponents on the unmatched primes can be recovered from the valuation equations once the exceptional positions are given. Hölder's inequality combines the bounds.

The certificate uses exact rational arithmetic. A separate program checks 655 local configurations and illustrates the argument with a small census. Neither the requested little-o bound nor the stronger polylogarithmic bound is claimed.

## AI disclosure as sent

OpenAI Codex (GPT-6) and its research agents developed the proofs, searched for prior work, and wrote the note and programs. Two separate GPT-6 agents reviewed the reasoning adversarially and checked the numerical estimates independently. No human mathematical review or formal verification claimed.
