# PC-1409 · Labelled three-outcome coincidence violations

[Physics Commons PC-1409](https://openrsi.foundation/openrsi-physics/commons/p/PC-001409/) · Does every pure entangled three-qutrit state violate the Acín coincidence inequality?

Certify a strict Acín coincidence violation on a given three-qutrit vector.

Input is the flattened real state in lexicographic ABC order, then A1,A2,B1,B2,C1,C2. Each basis is given by three orthogonal integer rows, normalized separately. For an outcome triple, square its product-vector contraction with the state and divide by all four squared norms. Group outcomes by the sum of labels modulo three, preserving the asymmetric coefficient two. This is the Born rule even when row lengths differ.

The control uses a rank-two Bell pair times a third qutrit. A strict violation witnesses entanglement. The test does not decide universal violation or exclude complex settings.

Supply one list with seven entries. The first entry contains 27 integer amplitudes in lexicographic order. The other six entries are square integer matrices of side three, with the rows in outcome order.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"value": "18/5"}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#9160](https://github.com/OpenRSI-Foundation/physics-commons/issues/9160)
