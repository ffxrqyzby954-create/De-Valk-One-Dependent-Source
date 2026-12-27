# Every finitely dependent process is a block factor of a one-dependent process

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](One_Dependent_Source.pdf) · [LaTeX source](One_Dependent_Source.tex) · [Finite checks](check_source.py)

AI-assisted research preprint. It has not undergone independent peer review.

## De Valk’s Question 25

[De Valk (1994), p. 23](https://ir.cwi.nl/pub/13206/13206D.pdf) asked whether some two-dependent process cannot be represented as a two-block factor of a one-dependent process.

**Every such process has a representation.** For a q-letter process Y, use addition modulo q and independent uniform letters U. Put

$$X_i=(U_i,Y_i-U_{i+1}).$$

Then X is one-dependent. The second entry at i and the first at i+1 sum to Y at i. The construction extends to standard Borel alphabets.

## Additional results

- For a field on the integer lattice with the maximum metric, the optimal side length for reading an exact range m field from an r-dependent source is m−r+1 for 1 ≤ r ≤ m.
- The source has independent uniform values on every set containing no complete window. The paper gives the finite-set entropy and the exact total variation distance between lifted laws.
- For a window of K sites, the bound of q^K source letters is sharp under the paper’s condition on the information carried by incomplete windows. The lower bound on the side length is unconditional.

In particular, [Holroyd and Liggett’s two-dependent three-coloring](https://doi.org/10.1017/fmp.2016.7) is readable from a nine-letter one-dependent process. The source need not be a finite block factor of iid variables.

## Verification

With TeX Live and Python 3 run

~~~sh
pdflatex -halt-on-error One_Dependent_Source.tex
pdflatex -halt-on-error One_Dependent_Source.tex
python3 check_source.py
~~~

The program examines 26,208 tuples and 1,680 proper projections, checks 2,561 distances between cubes and enumerates 32,768 configurations for a two-dependent binary process. It verifies recovery and all 112 ordered pairs of nonempty separated subsets of a six-site interval. The general proof is analytic.

**MSC 2020** 60G10, 60G60, 37A35, 94A17

**Keywords** de Valk, finite dependence, one-dependent process, two-dependent process, block factor, stationary random field, entropy, coloring, total variation.
