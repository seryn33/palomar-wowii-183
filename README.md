# WOWII 183 — Maximum degree and radius of the square

Let $G$ be a finite connected simple graph on at least two vertices. Write $L_s(G)$ for the
maximum number of leaves of a spanning tree and $b(G)$ for the largest order of an induced
bipartite subgraph. We prove

$$
L_s(G)+b(G)\ \ge\ \Delta(G^2)+2\operatorname{rad}(G^2).
$$

The square $G^2$ joins distinct vertices at distance one or two in $G$. Both the maximum
degree and the radius are taken in that square. Connectivity makes the radius finite, so the
Lean expression `radius.toNat` gives its ordinary integer value.

## Proof

Choose a vertex of maximum degree in the square. Grouping consecutive steps of walks in $G$
into pairs bounds twice the radius of the square by the chosen vertex's eccentricity in $G$
plus one.

For $n$ vertices, a connected domination and colouring argument gives $L_s+b\ge n+1$.
Counting distance layers then reduces any violation to a vertex with exactly one other
vertex outside its closed ball of radius two. A longest induced path through this pair
yields an induced cycle. Two applications of the gap lemma rule out this last case.

## Statement and source audit

[`Challenge.lean`](Challenge.lean) states `WrittenOnTheWallII.GraphConjecture183.conjecture183`
as in [formal-conjectures PR #10719](https://github.com/google-deepmind/formal-conjectures/pull/10719) at
[`7f6ac51a36c2a1d07822dadf3ea994648a836516`](https://github.com/google-deepmind/formal-conjectures/blob/7f6ac51a36c2a1d07822dadf3ea994648a836516/FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean).
[`Solution.lean`](Solution.lean) proves the same statement via
[`proof183`](WOWII183/Proof.lean). The two modules are built separately.

The source proof is [`WowiiLean/WOWII182_183.lean`](https://github.com/seryn33/wowii-lean/blob/3f1dd0633dbf216d7aeb21e6657e935a42fbf129/WowiiLean/WOWII182_183.lean#L1550) in
`seryn33/wowii-lean`, revision `3f1dd0633dbf216d7aeb21e6657e935a42fbf129` (Lean 4.34.1).
Its [`audit183` declaration](https://github.com/seryn33/wowii-lean/blob/3f1dd0633dbf216d7aeb21e6657e935a42fbf129/Audit.lean#L15) uses the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/e7cc25ef7907e85531f9d50f775cf9f341359c46/FormalConjectures/WrittenOnTheWallII/GraphConjecture183.lean) at `e7cc25ef7907e85531f9d50f775cf9f341359c46`.

```lean
theorem audit183.{u} : type_of% @WrittenOnTheWallII.GraphConjecture183.conjecture183.{u} := @proof183.{u}
```

The audit checks the type of the original proof directly against the formal-conjectures
declaration. The PR leaves that statement unchanged.

The port uses Mathlib alone and omits the formal-conjectures category attribute.
The [graph invariants](https://github.com/google-deepmind/formal-conjectures/tree/e7cc25ef7907e85531f9d50f775cf9f341359c46/FormalConjecturesForMathlib/Combinatorics/SimpleGraph) appear in the Challenge and
[`WOWII183/Defs.lean`](WOWII183/Defs.lean).

The declaration bodies from SpanningTree.lean and Induced.lean are copied from the supplied
formal-conjectures extracts. The complete upstream library was unavailable during the
offline port, so the extracts could not be independently compared with that revision.

In `graphSquare`, adjacency means `u ≠ v ∧ G.edist u v ≤ 2`, reconstructed from
SquareMetric.one_step and expand in the source proof. Its upstream declaration text was
unavailable for comparison.

## Provenance

[Samuel De Queiroz](https://orcid.org/0009-0003-7113-7784) ([`seryn33`](https://github.com/seryn33))
is the author and responsible maintainer.
Samuel De Queiroz supervised the AI models that assisted with the proof. The source
describes this assistance as substantial and does not identify the original models. OpenAI
Codex assisted with the Lean 4.35.0 port, documentation and local checks.
No independent human review of this port is claimed.

The [source account](https://github.com/seryn33/wowii-lean/blob/3f1dd0633dbf216d7aeb21e6657e935a42fbf129/README.md#status-and-prior-work)
reports that the [WOWII register](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) listed the problem as open,
pending review, on 16–17 December 2026.
The register records an AI-assisted candidate proof from Mattia Calzavara dated 26 November
2026, still unreviewed. Barlas Ardıç also posted a [proof of Conjecture
183](https://doi.org/10.5281/zenodo.24696228) on Zenodo on 30 November 2026
(doi:10.5281/zenodo.24696228).
Priority has not been established. Further credits and scope are in
[formalization.yaml](formalization.yaml) and [NOTICE](NOTICE).

## Build and verification

Lean and Mathlib are pinned to **v4.35.0**. Start in the repository root with the pinned
dependencies available locally. On a fresh networked installation, `lake exe cache get`
can populate the Mathlib cache before the build.

```sh
lake build
lake env leanchecker -v WOWII183.Defs
lake env leanchecker -v WOWII183.Proof
lake env leanchecker -v WOWII183
lake env leanchecker -v Challenge
lake env leanchecker -v Solution
printf '%s\n' 'import Solution' '#print axioms WrittenOnTheWallII.GraphConjecture183.conjecture183' | lake env lean --stdin
python3 scripts/check-lean-sources.py
python3 scripts/check-alignment.py
ruby scripts/validate-formalization.rb
```

Expect one unfinished-proof warning in the Challenge. The permitted axioms are
`propext`, `Quot.sound` and `Classical.choice`. The counts in the metadata refer to the
proof development. Comparator checks listed definitions by type and safety, so this
package also checks that the definition texts agree. The alignment script compares the
namespace, variables, local scope and statement to a digest of the pinned PR header.
Pass the original PR head file as its optional argument to compare directly.

On Linux with `bwrap` and cache access, run `bash scripts/verify-comparator.sh`.
The manual [Palomar workflow](.github/workflows/palomar-preflight.yml) calls the full
mechanical preflight for the selected commit. Its authorization statement is for a
responsible author or maintainer. Only run it if that describes you. Local checks do
not establish a Palomar preflight result or registration.

Licensed under the [Apache License 2.0](LICENSE).
