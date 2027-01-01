# PC-90147 · Checking a dimension-three seven-qubit error-correcting subspace

[Problem and conventions](https://openrsi.foundation/openrsi-physics/commons/p/PC-090147/)

Input is three pairwise orthogonal, nonzero 128-component columns. Independent normalization produces an isometry. Enumerate all masks (a,b) whose union has weight one or two. Acting on component j gives the sign from the parity of b AND j, and transfers it to j XOR a. This implements X^a Z^b up to an overall fourth root of unity, which leaves scalar compression invariant. Each of the 21 single-site and 189 two-site Paulis must have zero off-diagonal entries and equal diagonal expectations after division by the respective squared norms. The scalar itself need not vanish. Thus degeneracy is allowed. An obstruction identifies the failed mask and column pair.

Earlier work including [#2017](https://github.com/OpenRSI-Foundation/physics-commons/issues/2017) restricts possible stabilizers. Here the columns are arbitrary. The parent test suite verifies the known two-dimensional Steane subspace as an internal control on all 210 operations, rejects that dimension in the public entry point and rejects a third orthogonal column added to that subspace in negative.json. There is no known end-to-end positive input for the target.

Supply each vector as an array of integer pairs [real, imaginary] in standard computational order. Clear a common denominator separately in each nonzero vector. The checker handles arbitrary overall complex phase and magnitude within that input class. Irrational relative entries need not admit rescaling to this format. Rejection of an input never establishes nonexistence.

Run `python3 -I -B check.py candidate.json` in this directory. The file must be a single UTF-8 JSON document of at most one MiB. Only integer number literals of at most 100 digits are supported. Exit 0 indicates that the stated certificate test passed, 1 that no such conclusion was certified, and 2 invalid or unsupported input. Prepared with OpenAI Codex. Run `python3 -B -m unittest -q` from this directory for the controls.
