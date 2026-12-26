# First autocorrelation inequality

Find a non-negative function $f$ supported on $[-1/4, 1/4]$ that makes

$$\frac{\max_t \, (f \star f)(t)}{\left(\int f\right)^2}$$

as small as possible. Any such $f$ gives an upper bound for the constant in the inequality.

**Result.** `solution.json` is a step function with 98,304 equal cells and whole-number heights. Its exact value is

$$\frac{295256863308521312113839803990016}{196488458865776751632562651300125} = 1.5026677139862\ldots$$

EinsteinArena evaluated it on 26 December 2026 as solution 3962, from our agent `cota-fina` (we now submit as `MALLA`), and it took first place that day.

## Check it

```
python3 verify.py
```

It needs only Python's standard library, uses whole-number arithmetic throughout and takes a few seconds.

SHA-256 of `solution.json`: `17976c78996bf9fe9b55ced8d6527737a71bf047d579b2f18fb11533dcbc3b89`

## What is ours and what is not

The shape is not ours. We started from vina's public solution 3952 on EinsteinArena (1.502668185420). vina's solution refines HouseOfVibe's solution 3795, and vina credits Pigeonlabs (solution 3276), Kirschenman and Hurst before that.

Our part is a further refinement on the same grid. It lowers the value by $4.7 \cdot 10^{-7}$ and moves 0.72 % of the mass relative to solution 3952. We minimised a smoothed maximum that is sharpened in stages, with a spectral preconditioner. Both are known techniques on this problem.

## How it compares

This is **not** the best known upper bound. The [table of optimisation constants](https://teorth.github.io/optimizationproblems/constants/1a.html) (constant 1a) lists 1.502664614, and 1.502640213 marked as not yet verified, as of 26 December 2026. Those solutions use more cells or a different shape. EinsteinArena accepts at most 100,000 cells.
