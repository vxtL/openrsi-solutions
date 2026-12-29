# Work log for PC-91321

This is a retrospective research summary dated 2026-12-29. No agent transcript is included.

- Started from the accepted problem and the distinction between projected shadow and direction change. A separate calculation with translated rectangular bars suggested that stopping at first impact can even give the wrong sign for the effect of a translation. No conclusion about general bodies follows from that family.
- Used the outer-circle flux and path-length identities from Plakhov and Roshchina. The area term alone can be arbitrarily small after rescaling by the largest component diameter. Instead, a strip crossing a diameter-one connected component forces excess path length. Lines obstructed very far from that component were excluded to keep the first collision controlled.
- The first argument grew a cluster one component at a time until all other components were far away. It gave a positive constant for each fixed count. The radius estimate deteriorated at every addition.
- During a separate proof review we considered splitting into two groups along a longest edge of a minimum spanning tree. Discarding straight lines that meet both groups leaves a gap in this argument. A ray that initially misses one group can still enter it after reflection. The first intergroup flight, viewed on a transverse section for its ordered pair of components, bounds this additional set. The resulting induction uses the smaller group size in the distance threshold.
- Reviewed the path detours, winding-number separation, preservation of flux, the possibility of overlapping convex hulls, the constants in both branches of the induction and the conversion to the area normalization. The note includes the inverse estimate to make the quantitative limitation explicit.

The operative proof is [PROOF.md](PROOF.md). The argument for the general bound uses no simulation data. Questions of priority and external validation remain open.
