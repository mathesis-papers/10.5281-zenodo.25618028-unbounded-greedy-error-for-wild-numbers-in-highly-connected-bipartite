# Unbounded greedy error for wild numbers in highly connected bipartite graphs via the wheel of Anders, Foster-Greenwood, Garcia and Krawzik

**Authors:** Haobo Ma, Wenlin Zhang

Extending the wheel of Anders, Foster-Greenwood, Garcia and Krawzik (arXiv:2508.06711v1, Example 5.12), we answer Question 7.5 (p. 21). For all positive integers r and k there is a k-connected simple four-colored bipartite graph of wild number 5r on which every run of Algorithm 5.10 selects 6r edges. Greedy choices restrict to the constituent wheels of a vertex amalgamation. Replacing vertices with complete bipartite graphs connected in each color preserves the optimum and all greedy runs up to projection.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25618029](https://doi.org/10.5281/zenodo.25618029)
- Concept DOI: [https://doi.org/10.5281/zenodo.25618028](https://doi.org/10.5281/zenodo.25618028)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [anders-foster-greenwood-garcia-krawzik-2025-wild-number-greedy-gap](https://mathesis-omega-research.apps.chrono-ai.fun/papers/anders-foster-greenwood-garcia-krawzik-2025-wild-number-greedy-gap?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Unbounded greedy error for wild numbers in highly connected bipartite graphs via the wheel of Anders, Foster-Greenwood, Garcia and Krawzik. Mathesis, version 1. https://doi.org/10.5281/zenodo.25618029

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bfedd049bd3f4cbb692b2cb5d68867e519655a19/D5/S3/Combinatorics/EdgeLabeling/WildNumber/Result.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bfedd049bd3f4cbb692b2cb5d68867e519655a19/D5/S3/Combinatorics/EdgeLabeling/WildNumber/Result.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bfedd049bd3f4cbb692b2cb5d68867e519655a19/D5/S3/Combinatorics/EdgeLabeling/WildNumber/Result.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
