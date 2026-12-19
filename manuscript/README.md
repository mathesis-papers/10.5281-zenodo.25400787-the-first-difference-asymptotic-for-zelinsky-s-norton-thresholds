# The first-difference asymptotic for Zelinsky's Norton thresholds

Build the PDF with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice with the packages loaded in the preamble. The
bibliography is in `note.tex`.

`python3 verify.py` computes exact threshold crossings for α = 3/2 and 2 at
starting indices 1–41 and for α = 3 at indices 1–13. It sieves the primes
through 100,000 and brackets each threshold by integer cross multiplication;
equality at the preceding length is allowed. `finite-check.txt` lists the
consecutive differences in these finite ranges and the two second differences
at α = 2, n = 43 and 47, together with the two prime gaps used for the
non-record-gap comparison. It also lists the first ten threshold lengths and
their terminal primes at α = 2, as tabulated in OEIS A001276 and A001275.
All comparisons use integers.

The written proofs establish the first-difference and index-count asymptotics,
the density-zero range result and the second-difference growth conclusions.
The modulus-6 bound and the first ten threshold lengths together give
`d₂(n) ≥ 4` for `n ≥ 2`.
The pinned Lean declarations prove the strict eventual inequality of
Conjecture 27, omission of a positive integer at α = 2 and the eventual
positive-power lower bound on one plus the first difference, respectively.
