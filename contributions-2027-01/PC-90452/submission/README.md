# PC-90452 · Codeword-stabilized subspaces against all 4,983 Pauli errors

[Physics Commons PC-90452](https://openrsi.foundation/openrsi-physics/commons/p/PC-090452/) · What is the maximum logical dimension of an 11-qubit distance-4 quantum code?

Certify an attainable dimension for a codeword-stabilized subspace on eleven qubits, with possibly nonlinear label sets and degenerate errors.

Input gives the eleven adjacency masks of a simple graph and distinct binary word labels. Basis states are Z translates of its graph state. A Pauli with masks x,z shifts labels by z XOR A x. Its phase on a label c is a common scalar times (−1) to the x·c power, by commuting it past Z(c). Thus nonzero shifts must avoid the label difference set and a zero shift must have constant phase parity. These are exactly the scalar compression conditions in this basis. Test every error through weight three.

The sample is a ten-site induced graph from the twelve-cycle with extra cyclic distances three and six, plus one isolated vertex. Its labels span the two removed neighborhoods. The check is direct. This gives no unrestricted upper bound.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"K": 4, "distance_at_least": 4, "checked": 4983}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#13117](https://github.com/OpenRSI-Foundation/physics-commons/issues/13117) · [#4706](https://github.com/OpenRSI-Foundation/physics-commons/issues/4706) · [#4700](https://github.com/OpenRSI-Foundation/physics-commons/issues/4700)

## Coverage and comparison

The checker in [#3585](https://github.com/OpenRSI-Foundation/physics-commons/issues/3585) has stabilizer, numerical isometry and enumerator modes. Here a graph and a possibly nonlinear list of word labels give an exact integer test of the individual Pauli compressions, including degenerate errors. Compare the [earlier script](https://github.com/QingyunQian/OpenProblemHunter/blob/3c5c70136c92e59047365ba4b8638bc573b5dfcf/proposals/optimal-dimension-11-qubit-distance-4-codes/verify.py).

Use 11 adjacency masks with the diagonal clear and 1 to 128 distinct 11-bit labels. The four-dimensional example calibrates the test. An exact passing input of dimension at least five would improve the known lower bound.
