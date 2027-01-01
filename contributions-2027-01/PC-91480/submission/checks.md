# Local checks for PC-91480

Checked 2026-12-31. This folder contains a partial answer. No upload is implied.

## Prior results

- [#14372](https://github.com/OpenRSI-Foundation/physics-commons/issues/14372) and its pinned note. The prescribed incoming data give spherical probability normalization, with the factor two in the absorbed fraction. Zhang and Cui prove the isotropic result and supply a sign example at nonzero anisotropy.
- [#15380](https://github.com/OpenRSI-Foundation/physics-commons/issues/15380), accepted. The argument establishes the full criterion for very small anisotropy and several thick-slab exclusions. The author subsequently corrected the normalization of the squared spherical gradient. Section 3 here uses Lebesgue measure on the signed cosine interval for Legendre energies, exactly twice spherical probability measure. No error bound is imported from that argument.
- [#15527](https://github.com/OpenRSI-Foundation/physics-commons/issues/15527), accepted and independently reviewed. Its pinned note proves existence, uniqueness and simplicity of the ballistic threshold, regularity up to the singular forward endpoint and positive endpoint derivatives. The note explicitly leaves interior monotonicity unclaimed. Section 1 above uses those results. The present ordering proof uses a separate half-space expansion and a finite certificate.

A fresh search of both open and closed GitHub issues for 91480 returned exactly these three records. An open-issue search for the combination scattering, absorption and slab returned none. The literature search for HG slab absorption thresholds, first variation and diffuse-incidence scattering found [Tommasi et al.](https://arxiv.org/abs/1910.10553) and [finite-slab first passage](https://arxiv.org/abs/2607.00290) as related literature. The web search did not identify a result supplying the present all-parameter inequality. The proof uses neither paper.

## Replay

Use Python with python-flint 0.9.0 and enabled assertions.

```
python3 verify.py
tail upper bound: [0.00337689805329180613 +/- 1.38e-21]
prefix checks: 12567
grid minimum prior to analytic truncation allowance: [0.00687723283537740948 +/- 6.93e-22]
```

Only proof.md and verify.py are needed to reproduce the argument. Files in .work are local reading copies and exploratory calculations. Exclude them from any distribution.
