# Exact grid protocols for the remote CNOT

[PC-91265](https://openrsi.foundation/openrsi-physics/commons/p/PC-091265/) allows arbitrary fast local controls. This certificate checks a subclass of explicit protocols. The [original checker](https://github.com/OpenRSI-Foundation/physics-commons/issues/11316) concerns a fixed reference protocol. Compare [#12291](https://github.com/OpenRSI-Foundation/physics-commons/issues/12291) and [#13774](https://github.com/OpenRSI-Foundation/physics-commons/issues/13774). No faster protocol is asserted here.

Input has keys L (8, 16, 32, 64 or 128) and pulses, at most 180 operations in chronological order. The computational bits are qubits 1,2,3 from most to least significant. Write $z=\exp(i\pi/L)$.

* ["drift",t] evolves for $JT=t/L$, with integer $1\le t\le4L$. On a basis state with Z signs $a,b,c$, its phase is $z^{-tb(a+c)/2}$.
* ["phase",q,r] applies $\mathrm{diag}(1,z^r)$ on qubit q, with any integer r.
* ["local",q,A] applies a two-by-two matrix with entries [real,imaginary] in integers, divided by its common row norm. Rows must be nonzero, equally long and orthogonal.

All coefficients are computed modulo $z^L+1$, the irreducible cyclotomic polynomial for this power-of-two grid. Multiplication by $i$ shifts by $L/2$ with the same sign wrap. Dropping the local row normalizations only introduces a common nonzero scalar. The checker requires a single nonzero scalar times the exact eight-dimensional permutation, including the identity on the middle bit. Since the normalized product is unitary, this checks equality up to global phase. The integer comparison $2(\sum t)^2<3L^2$ tests strict improvement separately.

The control file uses a spectator X echo to isolate one edge for $JT=1/2$. Two local phases $-i$ turn its drift into controlled Z up to a scalar. Conjugation on the target by Hadamards gives an adjacent CNOT. In chronological order 12, 23, 12, 23 implements the remote CNOT with total $JT=2$. It passes the gate test, fails the time test and must exit 1. Shortening one delay fails exact synthesis. This discrete input class cannot prove a lower bound for continuous controls.

Run `python3 -I -B check.py candidate.json` in this directory. The file must be a single UTF-8 JSON document of at most one MiB. Only integer number literals of at most 100 digits are supported. Exit 0 indicates that the stated certificate test passed, 1 that no such conclusion was certified, and 2 invalid or unsupported input. Prepared with OpenAI Codex.
