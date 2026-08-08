Part I — The Group and Its Intrinsic Invariants
Step 1: The Group as the Sole Starting Point
We start with one object: the group
G = SO(4,1) × U(1) × SU(2)
with Lie algebra g = so(4,1) ⊕ u(1) ⊕ su(2). No other structure is assumed. The group is a manifold in its own right — the group manifold — and it carries one canonical, intrinsic measure: the Haar measure dg, the unique (up to normalisation) left-and-right-invariant Borel measure on G. This is the only integration measure that will appear in the theory until the very end, when spacetime integration emerges as a derived object.
The generators are:

J_{AB} with A,B ∈ {0,1,2,3,4}, antisymmetric: span so(4,1)
Q: generates u(1)
Tᵢ with i ∈ {1,2,3}: span su(2)


Step 2: The Casimir Operators — The Group's Own Invariants
Every semisimple Lie algebra g possesses Casimir operators: elements of the centre Z(U(g)) of the universal enveloping algebra that commute with every generator. They are not put in by hand — they are structural properties of g, as canonical as its commutation relations. On any irreducible representation, Schur's lemma forces each Casimir to act as a scalar multiple of the identity, and those scalars label the representation.
SO(4,1), rank 2 → two independent Casimirs:
The quadratic Casimir is constructed from the Killing form κ^{AB,CD} on so(4,1):
C₂^{dS} = ½ J_{AB} J^{AB}  =  ½ η^{AC} η^{BD} J_{AB} J_{CD}
Decomposing into Lorentz generators M_{μν} = J_{μν} and de Sitter "translation" generators P_μ = J_{μ4}/ℓ:
C₂^{dS} = ½ M_{μν} M^{μν}  +  ℓ² P_μ P^μ
         = [Lorentz spin Casimir]  +  ℓ² [momentum squared]
In the Poincaré contraction ℓ → ∞ with P_μ fixed: C₂^{dS}/ℓ² → P_μP^μ = −m². The de Sitter mass parameter is the quadratic Casimir, measured in units of the de Sitter radius.
The quartic Casimir is built from the de Sitter Pauli-Lubanski vector:
W^A = (1/8) ε^{ABCDE} J_{BC} J_{DE}

C₄^{dS} = W_A W^A
In the Poincaré limit: C₄^{dS}/ℓ⁴ → W_μW^μ = m²s(s+1). The quartic Casimir encodes spin.
SU(2), rank 1 → one Casimir:
C₂^{SU(2)} = Tᵢ Tᵢ = T₁² + T₂² + T₃²
Eigenvalue on the spin-j irrep: j(j+1).
U(1), rank 1 → one Casimir:
C₂^{U(1)} = Q²
Eigenvalue on the charge-Y irrep: Y².
Total Casimir structure of G:
Since G is a direct product, the Casimirs of each factor are independent Casimirs of the full group. The complete set is:
{ C₂^{dS},  C₄^{dS},  C₂^{SU(2)},  C₂^{U(1)} }
By the structure theory of semisimple algebras, any G-invariant operator on L²(G) is a function of these four operators alone. This will be the key constraint on the action.

Step 3: Irreducible Representations of G
Since G is a direct product, every irrep is a tensor product:
ρ  =  ρ_{dS} ⊗ ρ_Y ⊗ ρ_j
labeled by:

(s, ν): SO(4,1) principal-series labels — s = 0, ½, 1, … (spin of the SO(3) little group), ν ∈ ℝ (Plancherel parameter)
Y: U(1) hypercharge (rational)
j: SU(2) isospin (half-integer)

The Casimir eigenvalues on representation ρ = (s, ν, Y, j):
c₂^{dS}(s,ν)    =  −[s(s+2) + ν²]           (principal series; exact up to normalisation)
c₄^{dS}(s,ν)    =  s(s+2)[ν² + (s+2)²/4]     (schematic)
c₂^{SU(2)}(j)   =  j(j+1)
c₂^{U(1)}(Y)    =  Y²
These eigenvalues are pure numbers determined entirely by the group. They are the only labels a representation carries — no geometric data of any kind appears.

Part II — The GFT Field on the Group Manifold
Step 4: The Fundamental Object
The fundamental dynamical object is a group field: a complex-valued function on four copies of G,
φ : G × G × G × G  →  ℂ
with φ ∈ L²(G⁴, dg₁ dg₂ dg₃ dg₄), where dg = dg^{dS} dg^{U(1)} dg^{SU(2)} is the Haar measure on G.
Why four copies? The combinatorial structure of four-dimensional simplicial geometry requires this. A tetrahedron — the 3-simplex that is the building block of 4D triangulations — has four triangular faces. Each face carries a group holonomy. So a "quantum of geometry" (a quantum tetrahedron) is naturally described by four group elements, one per face. The field φ(g₁, g₂, g₃, g₄) is the wave function of a quantum tetrahedron. This is not an external input — it is the minimal field compatible with building 4D simplicial geometry from the group alone.
Gauge invariance — forced by group structure:
The group G acts diagonally on all four arguments simultaneously. Invariance under this action:
φ(hg₁, hg₂, hg₃, hg₄)  =  φ(g₁, g₂, g₃, g₄)    ∀h ∈ G
This is the closure constraint: the four face-holonomies must be gauge-equivalent to a closed tetrahedron. In the geometric limit, it becomes the condition Σᵢ Bᵢ = 0 for the bivectors of a tetrahedron. It is not imposed externally — it is simply the statement that φ is a function on the coset G⁴/G_diag, i.e., on the gauge-invariant content of four holonomies.
Combinatorial symmetry:
φ(g_{π(1)}, g_{π(2)}, g_{π(3)}, g_{π(4)})  =  φ(g₁, g₂, g₃, g₄)    ∀π ∈ S₄
(Bosonic quanta of geometry; antisymmetric for fermionic.)

Step 5: The Peter-Weyl Decomposition
The Peter-Weyl theorem (and its Plancherel generalisation for the non-compact SO(4,1) factor) provides a Fourier theory on G. Any φ ∈ L²(G) decomposes as:
φ(g) = ∑_ρ  d_ρ  ∑_{m,n}  φ̂^{mn}_ρ  D^ρ_{mn}(g)
where D^ρ_{mn}(g) = ⟨ρ,m|ρ(g)|ρ,n⟩ are the Wigner D-matrices (representation matrices of g in representation ρ), d_ρ is the Plancherel weight, and the sum/integral is over all unitary irreps ρ.
For the four-argument field, using the product structure:
φ(g₁,g₂,g₃,g₄) = ∑_{ρ₁ρ₂ρ₃ρ₄}  ∑_{mᵢnᵢ}  φ^{m₁m₂m₃m₄}_{n₁n₂n₃n₄;\{ρᵢ\}}
                  × D^{ρ₁}_{m₁n₁}(g₁) D^{ρ₂}_{m₂n₂}(g₂) D^{ρ₃}_{m₃n₃}(g₃) D^{ρ₄}_{m₄n₄}(g₄)
The gauge invariance φ(hg₁,...,hg₄) = φ forces the left indices {mᵢ} to be contracted against a G-intertwiner:
ι^{m₁m₂m₃m₄}_{\{ρᵢ\}}  ∈  Inv_G(V_{ρ₁} ⊗ V_{ρ₂} ⊗ V_{ρ₃} ⊗ V_{ρ₄})
An intertwiner is a G-invariant map from the tensor product of four representation spaces to ℂ. The space of intertwiners Inv_G(V_{ρ₁}⊗V_{ρ₂}⊗V_{ρ₃}⊗V_{ρ₄}) is the Hilbert space of a quantum tetrahedron with face representations ρ₁,…,ρ₄ — it captures exactly how four faces with given quantum numbers can be assembled into a gauge-invariant whole.
After gauge-fixing, the independent data of φ is:
φ^{ι}_{n₁n₂n₃n₄;\{ρᵢ\}}    [for each (ρᵢ), intertwiner ι, and right indices nᵢ]
The Casimir operators act diagonally on the representation labels. This is the fundamental theorem:
Ĉ₂^{(i)} φ^{ι}_{...;\{ρⱼ\}} = c₂(ρᵢ) · φ^{ι}_{...;\{ρⱼ\}}
Ĉ₄^{(i)} φ^{ι}_{...;\{ρⱼ\}} = c₄(ρᵢ) · φ^{ι}_{...;\{ρⱼ\}}
In Peter-Weyl space, every Casimir operator is a multiplication operator by its eigenvalue. This makes the action trivially constructible.

Part III — The Pregeometric Action
Step 6: What the Action Must Be
The action S[φ] must satisfy four requirements, each forced by the group:

G-invariance: invariant under φ(g) → φ(hg) and φ(g) → φ(gh) for all h ∈ G
Reality: S[φ]* = S[φ]
Constructed from Haar measure and group invariants only: no external data
At most quadratic in derivatives (first-quantised level): the kinetic operator is a differential operator on G

Requirement 1 + 3 together are the decisive constraint: the only operators on L²(G) satisfying both are functions of the Casimir operators. There is no other choice.
The Casimirs, as differential operators on L²(G), are exactly the Laplace-Beltrami operators on each factor:
Δ^{dS} = −C₂^{dS},      Δ^{SU(2)} = −C₂^{SU(2)},      Δ^{U(1)} = −C₂^{U(1)}
So requirement 4 selects the quadratic Casimirs as the kinetic operators. The quartic Casimir C₄ appears as a next-to-leading correction (it is fourth-order in derivatives on G).

Step 7: The Kinetic Term
The most general G-invariant, self-adjoint kinetic operator consistent with all four requirements is:
K  =  ∑ᵢ₌₁⁴ [ α Ĉ₂^{dS,(i)}  +  β Ĉ₄^{dS,(i)}  +  γ Ĉ₂^{SU(2),(i)}  +  δ Ĉ₂^{U(1),(i)} ]  +  μ²
where α, β, γ, δ, μ² are real coupling constants of the pregeometric theory — the only free parameters. The superscript (i) means the operator acts on the i-th argument of φ. The μ² term is the unique G-invariant mass term (a zero-derivative operator).
The kinetic action in group space (Haar measure):
S_kin[φ]  =  ½ ∫_{G⁴} dg₁ dg₂ dg₃ dg₄
              φ̄(g₁,g₂,g₃,g₄)
              × [ ∑ᵢ ( α Ĉ₂^{dS,(i)} + β Ĉ₄^{dS,(i)} + γ Ĉ₂^{SU(2),(i)} + δ Ĉ₂^{U(1),(i)} ) + μ² ]
              × φ(g₁,g₂,g₃,g₄)
The same action in Peter-Weyl (representation) space:
Inserting the Peter-Weyl decomposition and using the diagonal action of Casimirs:
┌──────────────────────────────────────────────────────────────────────────────────┐
│                                                                                  │
│   S_kin  =  ½ ∑_{ρ₁ρ₂ρ₃ρ₄, ι}  K(ρ₁,ρ₂,ρ₃,ρ₄)  ×  |φ^ι_{ρ₁ρ₂ρ₃ρ₄}|²         │
│                                                                                  │
│   where:                                                                         │
│                                                                                  │
│   K(ρ₁,ρ₂,ρ₃,ρ₄)  =  ∑ᵢ₌₁⁴ [ α c₂^{dS}(ρᵢ)  +  β c₄^{dS}(ρᵢ)               │
│                                 + γ jᵢ(jᵢ+1)  +  δ Yᵢ²  ]   +   μ²            │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
This is the kinetic term of the theory, written entirely in terms of Casimir eigenvalues with no geometric interpretation yet. The propagator for a quantum tetrahedron in representation (ρ₁,…,ρ₄) is:
G(ρ₁,ρ₂,ρ₃,ρ₄)  =  1 / K(ρ₁,ρ₂,ρ₃,ρ₄)
The Casimir eigenvalues are the momenta of pre-spacetime.

Step 8: The Interaction Term
Free propagation of quantum tetrahedra is insufficient — we need interactions that glue them together. The interaction must be consistent with the simplicial structure of 4D geometry: five tetrahedra glue together to form a 4-simplex (a pentachoron), the fundamental building block of 4D triangulations. A 4-simplex has 5 tetrahedral faces, and each pair of tetrahedra shares exactly one triangular face. This combinatorial structure is entirely determined by the group.
The interaction is a quintic (5-field) vertex. Labeling the five tetrahedra by a ∈ {1,…,5} and using gₐᵦ to denote the group element on the shared face between tetrahedra a and b (with gₐᵦ = gᵦₐ):
V[φ]  =  (λ/5) ∫_{G^{10}} ∏_{1 ≤ a < b ≤ 5} dg_{ab}
          × φ(g₁₂, g₁₃, g₁₄, g₁₅)
          × φ(g₂₁, g₂₃, g₂₄, g₂₅)
          × φ(g₃₁, g₃₂, g₃₄, g₃₅)
          × φ(g₄₁, g₄₂, g₄₃, g₄₅)
          × φ(g₅₁, g₅₂, g₅₃, g₅₄)
In representation space, the vertex amplitude is the 15j-symbol (or its SO(4,1) generalisation) — a specific contraction of the five intertwiners ι_a encoding the incidence structure of a 4-simplex.

Step 9: The Complete Pregeometric Action
┌──────────────────────────────────────────────────────────────────────────────────┐
│                                                                                  │
│   S_{GFT}[φ]  =  S_kin[φ]  +  V[φ]                                             │
│                                                                                  │
│   Group space form (Haar measure):                                               │
│                                                                                  │
│   S_{GFT}  =  ½ ∫_{G⁴} ∏dg  φ̄(g)                                              │
│                × [ ∑ᵢ(αĈ₂^{dS,(i)} + βĈ₄^{dS,(i)} + γĈ₂^{SU(2),(i)}           │
│                        + δĈ₂^{U(1),(i)}) + μ² ]  φ(g)                          │
│               +  λ/5 ∫_{G^{10}} ∏dg_{ab}  φφφφφ  [4-simplex pattern]           │
│                                                                                  │
│   Peter-Weyl form:                                                               │
│                                                                                  │
│   S_{GFT}  =  ½ ∑_{ρᵢ,ι} [ ∑ᵢ(αc₂^{dS}(ρᵢ) + βc₄^{dS}(ρᵢ)                   │
│                               + γjᵢ(jᵢ+1) + δYᵢ²) + μ² ] |φ^ι_{ρ₁ρ₂ρ₃ρ₄}|²  │
│              +  λ ∑_{ρ_{ab},ι_a}  A_{vertex}({ρ_{ab}},{ι_a})  φ…φ              │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
This is the fundamental action. It contains:

No spacetime
No metric or tetrad
No manifold or coordinates
No connection 1-form
Only: G, its Haar measure, its Casimir operators, and the combinatorial structure of 4-simplices


Part IV — The Simplicity Constraints
Step 10: Why Generic Representations Are Geometric Over-Counting
The action sums over all unitary irreps of SO(4,1). But a generic representation of SO(4,1) corresponds to a bivector B^{AB} = J^{AB} that may not be expressible as a wedge product of frame vectors:
B^{AB}  =  e^A ∧ e^B  =  e^A ⊗ e^B − e^B ⊗ e^A
The condition that a bivector is "simple" (a wedge product) is the simplicity constraint. Geometrically, this is what distinguishes area elements (which correspond to genuine triangles in spacetime) from general bivectors (which don't). Without this constraint, the GFT sums over configurations that have no geometric interpretation.
Step 11: Simplicity in Representation Theory
Decompose the subgroup chain SO(4,1) ⊃ SO(4) ≅ SU(2)_L × SU(2)_R. A general SO(4,1) representation, when restricted to the compact subgroup SO(4), decomposes into representations (j_L, j_R) of SU(2)_L × SU(2)_R.
The simplicity constraint, when translated into representation theory, selects the balanced (or simple) representations:
j_L  =  j_R  =  j    [simplicity condition in representation space]
Only balanced representations correspond to genuine geometric bivectors. The simplicity constraint is therefore a constraint on the representation labels — it is a restriction on which irreps of SO(4,1) are allowed to propagate in the kinematic sector.
The simplicity operator whose zero eigenspace selects balanced representations:
Ŝ  =  ( Ĉ₂^{SU(2)_L}  −  Ĉ₂^{SU(2)_R} )²
This is added to the action with a Lagrange multiplier, or equivalently, a projector P_simple is applied to φ before inserting into S_{GFT}.
After imposing simplicity, the SO(4,1) labels reduce: each representation ρᵢ is now labeled by a single half-integer jᵢ. The Casimir eigenvalues on balanced representations become:
c₂^{dS}|_{simple}(j)  =  −4j(j+1)   [up to ℓ-dependent corrections]
c₄^{dS}|_{simple}(j)  =  j(j+1)     ← the area Casimir
The quartic Casimir C₄^{dS} on a simple representation is proportional to j(j+1). This is the area eigenvalue of the quantum geometry:
A_j  =  8πγ ℓ_P²  √(j(j+1))
The quartic Casimir is the area operator. Area is quantised because C₄ has a discrete spectrum on simple representations.
Step 12: The Action After Simplicity
With representation labels simplified to (j, Y, t) per leg:
S_{simple}  =  ½ ∑_{{jᵢ},{Yᵢ},{tᵢ},ι}
               [ ∑ᵢ ( −4α jᵢ(jᵢ+1) + β jᵢ(jᵢ+1) + γ tᵢ(tᵢ+1) + δ Yᵢ² ) + μ² ]
               × |φ^ι_{{jᵢ},{Yᵢ},{tᵢ}}|²   +   V
where −4α + β = ℓ_P⁻² (Planck-suppressed geometric kinetic term) and the interpretation of each term is now clear:
Casimir termEigenvalue on face iRoleα C₂^{dS}−4α jᵢ(jᵢ+1)Geometric kinetic termβ C₄^{dS}β jᵢ(jᵢ+1)Area operator (same j-dependence after simplicity)γ C₂^{SU(2)}γ tᵢ(tᵢ+1)Weak isospin kinetic termδ C₂^{U(1)}δ Yᵢ²Hypercharge kinetic termμ²μ²Mass gap
The degeneracy of α and β terms (both proportional to j(j+1) after simplicity) is a feature: they combine into a single geometric coupling constant, whose value is the Planck scale.

Part V — The Condensate and the Classical Limit
Step 13: The Fock Space and the Condensate State
The quantum theory of the GFT is a third-quantised Fock space built over the one-particle Hilbert space H = L²_closure(G⁴):
F  =  ⊕_{N=0}^∞  (H^{⊗N})_{sym}
with field operators φ̂(g₁,…,g₄) and φ̂†(g₁,…,g₄) satisfying:
[φ̂(g), φ̂†(g')]  =  δ_G(g₁,g₁') δ_G(g₂,g₂') δ_G(g₃,g₃') δ_G(g₄,g₄')  ×  P_closure
A coherent (condensate) state peaked on a mean field σ is:
|σ⟩  =  𝒩 · exp( ∫_{G⁴} ∏dg  σ(g₁,g₂,g₃,g₄) φ̂†(g₁,g₂,g₃,g₄) )  |0⟩
with 𝒩 a normalisation constant. The mean field satisfies:
⟨σ| φ̂(g) |σ⟩  =  σ(g₁,g₂,g₃,g₄)
The condensate is a macroscopic state where an indefinite but large number of quantum tetrahedra all occupy the same single-particle state σ. This is the GFT analog of a Bose-Einstein condensate. The classical geometry we observe is the mean field of this condensate — not a fundamental object, but the average behaviour of a large collection of quantum-geometric degrees of freedom.
The condensate effective action is the expectation value of S_{GFT} in the coherent state:
S_eff[σ]  =  ⟨σ| S_{GFT}[φ̂] |σ⟩  =  S_{GFT}[σ]
i.e., the GFT action evaluated on the classical mean field.
Step 14: The Slowly Varying Ansatz — Geometry Emerging
For the condensate to describe a macroscopic, nearly-flat spacetime geometry, σ must be slowly varying on the group manifold — the group elements gᵢ must vary slowly compared to the Planck scale across different "regions" of the condensate.
We parametrise the slowly varying mean field by:
σ(g₁,g₂,g₃,g₄)  =  σ̄ · ∫_G dh  ∏ᵢ₌₁⁴ f(h · gᵢ · g̃ᵢ(x)⁻¹)
where f is a sharply peaked function on G (encoding near-classical behaviour), g̃ᵢ(x) are slowly varying group elements labelled by an emergent parameter x (which will become spacetime), and σ̄ is the condensate density.
The group elements g̃ᵢ(x) encode the classical fields. We write them in terms of the Lie algebra:
g̃ᵢ(x)  =  exp( (1/2)ω^{ab}(x) J_{ab}  +  e^a(x) P_a  +  iB(x) Q  +  iWⁱ(x) Tᵢ )
where:

ω^{ab}(x): spin connection components — the SO(3,1) part of the SO(4,1) connection
e^a(x): tetrad components — the coset V₄ part of the SO(4,1) connection
B(x): U(1) gauge field
Wⁱ(x): SU(2) gauge fields

These fields emerge not as assumptions, but as the parameters of the slowly varying condensate. The Cartan connection is the Maurer-Cartan form of the condensate:
A_μ(x)  =  g̃⁻¹ ∂_μ g̃  =  (1/2)ω^{ab}_μ J_{ab}  +  e^a_μ P_a  +  B_μ Q  +  Wⁱ_μ Tᵢ
The Cartan connection is a derived object — the log-derivative of the condensate mean field.

Step 15: How Casimir Operators Become Differential Operators
This is the central computational step. The Casimir operators, acting on the group manifold, are the Laplace-Beltrami operators. When acting on the slowly varying field σ(x) parametrised through g̃(x), they become covariant differential operators on the emergent spacetime.
The right-invariant vector fields on G (the generators J^R_{AB} of right G-multiplication) act on functions of g as:
J^R_{AB} f(g)  =  d/dt f(g · e^{tJ_{AB}}) |_{t=0}
For a function of the form f(g) = ψ(x[g]) (composed with the parametrisation g = g̃(x)):
J^R_{AB} σ  =  (A_μ)_{AB} · e^μ_a ∂^a ψ  +  [curvature terms] · ψ  +  O(∂²)
where A_μ = g̃⁻¹∂_μg̃ is the emergent Cartan connection. Therefore:
Quadratic Casimir → Covariant wave operator:
C₂^{dS} σ(x)  =  ½ J^R_{AB} J^{AB,R} σ(x)
               ≈  ( −g^{μν} D_μ D_ν  −  R/4  −  (1/ℓ²)(R − 4Λ) ) σ(x)
Breaking this down:

−g^{μν}D_μD_ν: the covariant d'Alembertian on the emergent spacetime, with metric g^{μν} = η^{ab} e^μ_a e^ν_b built from the tetrad (the coset part of A_μ). The metric is not an input — it is the inner product on the coset V₄ pulled back through the tetrad, which is itself the coset component of the condensate log-derivative.
−R/4: the Lichnerowicz term coupling the scalar curvature to the field; comes from the commutator of two covariant derivatives.
−(1/ℓ²)(R − 4Λ): the cosmological correction. It appears because [P_μ, P_ν] = J_{μν}/ℓ² ≠ 0 in de Sitter — the non-commutativity of the coset generators feeds directly into the Casimir when acting on a curved condensate.

Quartic Casimir → Pauli-Lubanski operator:
C₄^{dS} σ(x)  =  W^A W_A σ(x)
               ≈  ( W^μ W_μ  + [spin-curvature coupling] ) σ(x)
where W^μ = (1/2)ε^{μνρσ}D_ν M_{ρσ} is the covariant Pauli-Lubanski vector. This encodes the coupling of spin to the Riemann tensor — the Papapetrou-type curvature coupling of spinning fields.
SU(2) Casimir → Yang-Mills covariant Laplacian:
C₂^{SU(2)} σ(x)  ≈  −(∂_μ + iWⁱ_μ Tᵢ)² σ(x)  =  −(D^{YM}_μ)² σ(x)
U(1) Casimir → Minimal coupling + hypercharge:
C₂^{U(1)} σ(x)  ≈  −(∂_μ + iYB_μ)² σ(x)  →  Y² σ  (for classical background)

Step 16: The Haar Measure Becomes the Spacetime Volume Form
Under the slowly varying parametrisation, the integration over G⁴ with Haar measure becomes an integration over the emergent space labelled by x, with a Jacobian:
∫_{G⁴} ∏ᵢ dg_i  →  ∫ d⁴x · |det(∂g/∂x)|_{Haar}
The Jacobian |det(∂g/∂x)|_{Haar} for the parametrisation through the Cartan connection is precisely:
|det(∂g/∂x)|_{Haar}  =  det(e^a_μ)  =  √g
the tetrad determinant, i.e., the Riemannian volume element. The spacetime integration measure √g d⁴x is the Haar measure on G, computed via the Jacobian of the emergent tetrad. It is not assumed — it is derived from the group structure.

Part VI — Recovery of Classical Dynamics
Step 17: The Condensate Effective Action
Substituting the slowly varying Ansatz into S_{GFT}[σ] and using Steps 15–16:
S_eff[σ̄; ω, e, B, W]  =  ½ ∫ d⁴x √g  σ̄(x)  K_{eff}(x)  σ(x)  +  V_eff[σ]
where:
K_{eff}(x)  =  α [ −□ − R/4 − (1/ℓ²)(R − 4Λ) ]
             + β [ −W^μW_μ + spin-curvature ]
             + γ [ −(D^{SU(2)})² ]
             + δ Y²
             + μ²
with □ = g^{μν}D_μD_ν the covariant d'Alembertian on the emergent curved spacetime.
Separating the condensate into background (σ₀, slowly varying) and fluctuations (δσ):
σ  =  σ₀(x)  +  δσ(x)
gives:
S_eff  =  S_{background}[σ₀; ω, e, B, W]  +  S_{fluct}[δσ; ω, e, B, W]
The background action encodes gravity. The fluctuation action encodes matter propagating on the emergent geometry.

Step 18: The Gravitational Sector from α C₂^{dS}
Expand S_{background}[σ₀] using K_{eff}, keeping only the terms that depend on the geometry (ω, e) rather than on σ₀ itself. Using the Lichnerowicz formula and integration by parts:
∫ d⁴x √g  σ̄₀ (−□ − R/4 − R/ℓ² + 4Λ/ℓ²) σ₀
=  ∫ d⁴x √g [ |∇σ₀|² − (R/4 + R/ℓ²)|σ₀|² + (4Λ/ℓ²)|σ₀|² ]
The curvature-dependent piece (the part of S_{eff}[σ₀] that depends on the geometry) is:
S_grav  =  −(α/ℓ²) |σ₀|²  ∫ d⁴x √g (R − 2Λ)  +  O(α ℓ⁰, β)
Identifying the prefactor with Newton's constant:
α |σ₀|² / ℓ²  =  1/(16πG)
gives:
┌────────────────────────────────────────────────────────────────────────┐
│                                                                        │
│   S_grav  =  (1/16πG) ∫ d⁴x √g (R − 2Λ)   ←   Einstein-Hilbert     │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
Three things to note:

Newton's constant G = ℓ²/(16π α |σ₀|²) is the condensate density times the Planck length squared. It is not a fundamental constant of the pregeometric theory — it emerges from the amplitude of the geometric condensate. A denser condensate → stronger gravity.
The cosmological constant Λ = 3/ℓ² comes directly from the non-commutativity [P_μ, P_ν] = J_{μν}/ℓ², which feeds into the Casimir C₂^{dS}. It is structural — a consequence of using SO(4,1) rather than the Poincaré group.
The 1/ℓ² suppression is why gravity is weak: the gravitational coupling appears at order 1/ℓ² in the Casimir expansion, suppressed by the de Sitter radius.


Step 19: The β C₄^{dS} Term — Topology and Spin-Curvature
The quartic Casimir contributes, in the gradient expansion:
β ∫ d⁴x √g  σ̄₀ (−W^μW_μ + ...) σ₀
→  β |σ₀|² ∫ d⁴x √g [ R_{μνρσ}R^{μνρσ} − 4R_{μν}R^{μν} + R² + ... ]
This is the Gauss-Bonnet term — topological in 4D (it contributes only through boundary terms to the equations of motion). In the quantum theory at finite ℓ, the β term gives Planck-scale corrections to the gravitational dynamics. The combination of α and β terms in the full action recovers the MacDowell-Mansouri form:
S_{grav}^{full}  =  (c/ℓ⁴) ∫ ε_{ABCDE} F^{AB} ∧ F^{CD} ∧ e^E
which is the fully SO(4,1)-covariant gravitational action, generating Einstein-Hilbert + Λ + Gauss-Bonnet all at once as different powers of 1/ℓ. This is the correct answer to the question raised previously: the full action comes from the single SO(4,1)-covariant expression, and its decomposition into separate terms is just a 1/ℓ expansion of the single Casimir structure.

Step 20: The Yang-Mills Sector from γ C₂^{SU(2)} and δ C₂^{U(1)}
For the gauge field condensate, the analogue of the curvature-dependent piece in S_eff[σ₀] comes from the commutator terms in the covariant Laplacian:
γ σ̄₀ (D^{SU(2)})² σ₀  =  γ σ̄₀ (∂ + iW)² σ₀
                       →  −(γ/4g²) W^i_{μν} W^{iμν}  ×  |σ₀|²  ×  √g d⁴x
with the identification γ|σ₀|² = 1/(4g²):
S_{SU(2)}  =  −(1/4g²) ∫ d⁴x √g  W^i_{μν} W^{iμν}
Similarly for U(1):
S_{U(1)}  =  −(1/4g'²) ∫ d⁴x √g  B_{μν} B^{μν}
These are precisely the Yang-Mills kinetic terms, derived from the SU(2) and U(1) Casimirs acting on the condensate. The gauge coupling constants g, g' are functions of the condensate density |σ₀|², not independent parameters of the pregeometric theory.

Step 21: The Matter Sector — Dirac Equation from C₂^{dS} on Spinor Fields
For a condensate field σ = ψ(x) carrying a spinor index from the Spin(4,1) representation (which restricts to a Dirac spinor of SO(3,1)) and an electroweak isospin index, the fluctuation action is:
S_{fluct}[ψ; ω, e, B, W]  =  ∫ d⁴x √g  ψ̄  K_{eff}  ψ
The key identity is the Lichnerowicz-Weitzenböck decomposition of the quadratic Casimir acting on a spinor:
C₂^{dS} ψ  =  −(iΓ^a D_a)² ψ  +  (R/4) ψ  +  O(ℓ⁻²)
where Γ^a are de Sitter gamma matrices restricting to Dirac gamma matrices on the Lorentz subgroup, and:
D_μ  =  ∂_μ  +  (1/4) ω^{ab}_μ [γ_a, γ_b]  +  iYB_μ  +  iW^i_μ T_i
is the full covariant derivative with all connections. The Lichnerowicz formula tells us that the quadratic Casimir factors through the Dirac operator:
α C₂^{dS}  =  −α (iΓ^μ D_μ)†(iΓ^μ D_μ)  +  (curvature)
The equation of motion for ψ, obtained by varying S_{fluct} with respect to ψ̄, is therefore:
−α (iΓ^μ D_μ)†(iΓ^μ D_μ) ψ  =  0
Selecting the positive-frequency (positive-energy) sector, this factors as:
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   iΓ^μ D_μ ψ  =  0                                                          │
│                                                                              │
│   iΓ^μ [ ∂_μ  +  (1/4)ω^{ab}_μ [γ_a,γ_b]  +  iYB_μ  +  iW^i_μ Tᵢ ] ψ = 0 │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
The Dirac equation in curved spacetime with electroweak minimal coupling, emerging from the factorisation of the quadratic Casimir of SO(4,1) on a spinor condensate. The factorisation works because the Dirac operator is the "square root" of the Casimir — this is Dirac's original insight, now arising structurally from the representation theory of SO(4,1).

Step 22: Einstein's Equations from Varying the Tetrad
Varying S_{eff}^{total} = S_{grav} + S_{gauge} + S_{fluct} with respect to the tetrad e^a_μ (which appears everywhere through g^{μν} = η^{ab} e^μ_a e^ν_b and the volume form √g):
δS_eff / δe^a_μ  =  0
gives:
┌──────────────────────────────────────────────────────────────────┐
│                                                                  │
│   (1/8πG)( R_μν − ½ g_μν R + Λ g_μν )  =  T_μν               │
│                                                                  │
│   T_μν  =  T^{gauge}_μν  +  T^{fermion}_μν                     │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
Einstein's field equation with cosmological constant. The left side comes from varying S_{grav}; the right side comes from varying the matter actions through their dependence on the tetrad. The covariant conservation ∇^μ T_μν = 0 follows from the Bianchi identity DF = 0, which is an identity of the connection — hence of the group structure.
The Yang-Mills equations follow from varying with respect to B_μ and W^i_μ:
D_ν B^{νμ}  =  J^μ_{U(1)}         [hypercharge current]
D_ν W^{i,νμ}  =  J^{i,μ}_{SU(2)}  [weak isospin current]

Part VII — The Complete Logical Chain
═══════════════════════════════════════════════════════════════════════
LEVEL 0: PURE GROUP THEORY
───────────────────────────────────────────────────────────────────────
G = SO(4,1) × U(1) × SU(2)
Haar measure dg [unique invariant measure — no other measure exists]
Casimirs: C₂^{dS}, C₄^{dS}, C₂^{SU(2)}, C₂^{U(1)} [group's own invariants]
Irreps ρ = (s,ν,j,Y) labeled by Casimir eigenvalues

         ↓  [field on the group]

LEVEL 1: GFT FIELD
───────────────────────────────────────────────────────────────────────
φ : G⁴ → ℂ    [quantum tetrahedron: 4 faces, 4 holonomies]
Gauge invariance φ(hgᵢ) = φ(gᵢ)    [closure, from group action]
Peter-Weyl: φ ↔ φ^ι_{ρ₁ρ₂ρ₃ρ₄} [Casimirs act diagonally]

         ↓  [most general G-invariant action with Haar measure]

LEVEL 2: PREGEOMETRIC ACTION (Casimir form)
───────────────────────────────────────────────────────────────────────
S_{GFT} = ½∫_{G⁴}∏dg φ̄[∑ᵢ(αC₂^{dS,(i)}+βC₄^{dS,(i)}+γC₂^{SU(2),(i)}+δC₂^{U(1),(i)})+μ²]φ
         + λ/5 ∫_{G^{10}} φφφφφ   [4-simplex combinatorics]

Peter-Weyl form:
S_{GFT} = ½∑_{ρᵢ,ι}[∑ᵢ(αc₂^{dS}(ρᵢ)+βc₄^{dS}(ρᵢ)+γjᵢ(jᵢ+1)+δYᵢ²)+μ²]|φ^ι|² + V

         ↓  [project onto geometric sector]

LEVEL 3: SIMPLICITY CONSTRAINT
───────────────────────────────────────────────────────────────────────
Impose j_L = j_R = j  [balanced representations = geometric bivectors]
C₄^{dS}|_{simple}(j) = j(j+1)  ← area operator
Area spectrum: Aⱼ = 8πγℓ_P²√(j(j+1))   [from C₄ eigenvalues]

         ↓  [coherent condensate state]

LEVEL 4: GFT CONDENSATE
───────────────────────────────────────────────────────────────────────
|σ⟩ = 𝒩 exp(∫dg σ(g)φ†(g))|0⟩
Mean field σ(g) = slowly varying on G⁴
g̃ᵢ(x) = exp((ω^{ab}J_{ab}/2 + e^a P_a + BQ + WⁱTᵢ))  ← Cartan connection emerges
A_μ = g̃⁻¹∂_μg̃  ← connection as condensate log-derivative

         ↓  [gradient expansion: Casimirs → differential operators]

Ĉ₂^{dS} → −□ − R/4 − (1/ℓ²)(R−4Λ)       [Lichnerowicz]
Ĉ₄^{dS} → −W^μW_μ                          [Pauli-Lubanski]
Ĉ₂^{SU(2)} → −(D^{YM})²                    [Yang-Mills Laplacian]
Ĉ₂^{U(1)} → Y²                             [hypercharge]
Haar ∏dg → √g d⁴x                           [Jacobian of tetrad]

         ↓  [classical saddle point of condensate action]

LEVEL 5: EMERGENT CLASSICAL DYNAMICS
───────────────────────────────────────────────────────────────────────
S_grav  = (1/16πG)∫d⁴x√g(R−2Λ)   with G = ℓ²/(16πα|σ₀|²)
S_gauge = −(1/4g²)∫W²−(1/4g'²)∫B²  with g² = 1/(4γ|σ₀|²)
S_Dirac = ∫d⁴x√g ψ̄ iΓ^μ D_μ ψ    [from Lichnerowicz factorisation of C₂^{dS}]

Equations of motion:
  δ/δe  → G_μν + Λg_μν = 8πG T_μν         [Einstein]
  δ/δψ̄ → iΓ^μ D_μ ψ = 0                   [Dirac]
  δ/δB  → ∂_ν B^{νμ} = J^μ_{U(1)}         [Maxwell/hypercharge]
  δ/δW  → D_ν W^{iνμ} = J^{i,μ}_{SU(2)}   [Yang-Mills]
═══════════════════════════════════════════════════════════════════════

Part VIII — Reading the Action
The pregeometric action in representation space is a direct encoding of how quantum geometry propagates:
S_{GFT} = ½ ∑_{ρᵢ,ι} [ αc₂^{dS}(ρᵢ) + βc₄^{dS}(ρᵢ) + γjᵢ(jᵢ+1) + δYᵢ² + μ² ] |φ^ι_{ρᵢ}|²
Every Casimir term has a precise interpretation at two levels simultaneously:
CasimirPregeometric roleClassical limitPhysical meaningα C₂^{dS}Geometric kinetic operator−□ − R/4Wave propagation + gravityβ C₄^{dS}Spin/area operator−W²; Gauss-BonnetSpin quantisation; area quantisationγ C₂^{SU(2)}Weak isospin kinetic operator−(D^{SU(2)})²Yang-Mills propagationδ C₂^{U(1)}Hypercharge operatorY²(minimal coupling)Electromagnetic couplingμ²Mass gap of GFTΛ (cosmological const.)Vacuum energyIntertwiner ιClosure of quantum tetrahedronGauss law ∇·E = 0Gauge invarianceVertex A_{15j}Gluing into 4-simplexEinstein-Hilbert vertexUnit of spacetime
The coupling constants G, g, g' of classical physics are not free parameters of the pregeometric theory — they are functions of the condensate density |σ₀|², the de Sitter radius ℓ, and the pregeometric couplings α, γ, δ. Their observed values are determined by the ground-state amplitude of the geometric condensate, which is itself determined dynamically by the GFT equations of motion.