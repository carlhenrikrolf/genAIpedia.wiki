# Ordered Algebraic Structures in Measurement Theory

**Ordered algebraic structures** play a central role in the foundations of measurement, providing the mathematical framework for representing empirical relations — such as comparisons of intensity, preference, or similarity — as numerical scales. The classification of scale types by their algebraic structure, initiated by Stevens and formalised by the *Foundations of Measurement* programme, connects the theory of ordered monoids, groups, and related structures to the practice of psychophysical and behavioural measurement.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup>

## Ordered monoids

An **ordered monoid** is a triple $(M, \cdot, e, \leq)$ where $(M, \cdot, e)$ is a monoid (a set with an associative binary operation and an identity element $e$) and $\leq$ is a partial order compatible with the operation:<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup>

$$a \leq b \implies a \cdot c \leq b \cdot c \text{ and } c \cdot a \leq c \cdot b$$

This is called **translation compatibility** (or translation invariance). If the monoid operation is commutative, the left and right conditions are equivalent.

### Cancellation

Translation compatibility in its standard form (a one-directional implication) does **not** imply the cancellation property ($a \cdot c = b \cdot c \implies a = b$). A counterexample is the natural numbers under $\max$: $\max$ is associative, commutative, has identity 0, and is compatible with the usual order, but $\max(1, 5) = \max(2, 5)$ while $1 \neq 2$.<sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup>

If the compatibility axiom is strengthened to a **biconditional** — $a \leq b \iff a \cdot c \leq b \cdot c$ — then cancellation follows by antisymmetry of the order. This stronger form is sometimes called **order-reflecting** compatibility.

A **cancellative commutative monoid** can always be embedded into an abelian group via the **Grothendieck construction**, which formally introduces inverses. This is how $\mathbb{Z}$ is constructed from $\mathbb{N}$, or $\mathbb{Q}_{>0}$ from $(\mathbb{N}_{>0}, \times)$.<sup><a name="cite_ref-2_2" href="#cite_note-2">[2]</a></sup>

### Pointed ordered monoids

A **pointed ordered monoid** $(M, +, 0, \leq)$ in which $0$ is the least element ($0 \leq m$ for all $m \in M$) provides a natural model for unipolar magnitudes — quantities that range from a minimum (zero, or absence) to unbounded positive values. Examples in psychophysics include loudness, brightness, and pressure intensity. In the *Foundations of Measurement* framework, these correspond to **extensive measurement** structures, which yield ratio-scale representations into $(\mathbb{R}_{\geq 0}, +, \leq)$.<sup><a name="cite_ref-1_1" href="#cite_note-1">[1]</a></sup>

## Ordered groups

An **ordered abelian group** $(G, +, 0, \leq)$ is an abelian group equipped with a total order compatible with the group operation:

$$a \leq b \implies a + c \leq b + c$$

The existence of inverses means that for every positive element $g > 0$, there is a corresponding negative element $-g < 0$. The identity $0$ serves as the boundary between positive and negative elements.<sup><a name="cite_ref-2_3" href="#cite_note-2">[2]</a></sup>

Ordered abelian groups provide a natural model for **bipolar** quantities with a meaningful neutral point, such as temperature deviations from a reference, gains and losses in utility theory, or — potentially — hedonic valence with a neutral point between pleasure and pain.

### Conditional compatibility

For multiplicative structures that include negative elements, the standard translation compatibility axiom fails: multiplying both sides of an inequality by a negative number reverses the order. The remedy is **conditional compatibility**, which relativises the axiom to the sign of the multiplier:<sup><a name="cite_ref-2_4" href="#cite_note-2">[2]</a></sup>

- $a \leq b$ and $c \geq e \implies a \cdot c \leq b \cdot c$ (multiplication by a positive element preserves order)
- $a \leq b$ and $c \leq e \implies b \cdot c \leq a \cdot c$ (multiplication by a negative element reverses order)

For additive structures on $\mathbb{R}$, both conditions reduce to the standard unconditional axiom, since adding a negative number is equivalent to subtracting a positive one.

## Torsors

A **torsor** (or principal homogeneous space) over an ordered abelian group $(G, +, 0, \leq)$ is a set $T$ with a free and transitive action of $G$: for any two elements $t_1, t_2 \in T$, there exists a unique $g \in G$ such that $t_2 = t_1 + g$.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup>

A torsor captures a structure where *differences* between elements are meaningful and behave like group elements, but there is no privileged zero or reference point. Choosing any element of $T$ as a basepoint recovers the group $G$; different choices of basepoint give different but isomorphic identifications.

In measurement theory, torsors correspond to **interval scales**: scales where differences are meaningful but the zero is conventional, such as temperature in Celsius or calendar time. The admissible transformations are positive affine maps $x \mapsto ax + b$, which correspond to changes of origin ($b$) and unit ($a$) — precisely the symmetries that leave differences meaningful while relocating zero.<sup><a name="cite_ref-1_2" href="#cite_note-1">[1]</a></sup>

## Relation to scale types

The Stevens–Krantz–Luce classification of scale types corresponds to a hierarchy of ordered algebraic structures:<sup><a name="cite_ref-1_3" href="#cite_note-1">[1]</a></sup>

| Scale type | Algebraic structure | Distinguished element | Admissible transformations |
|---|---|---|---|
| Ordinal | Totally ordered set | None | Monotone functions |
| Interval | Torsor over ordered abelian group | No natural zero | Positive affine: $x \mapsto ax + b$ |
| Ratio | Pointed ordered monoid/group | Natural zero (floor) | Similarity: $x \mapsto ax$ |
| Absolute | Unique representation | Natural zero and unit | Identity only |

The progression from ordinal to ratio involves adding algebraic structure: an ordinal scale has only an ordering; an interval scale adds a meaningful difference operation (group structure on differences); a ratio scale adds a meaningful zero (pointing the group, recovering a monoid).

## Aczél's theorem

Aczél's theorem characterises the continuous associative commutative operations on $\mathbb{R}$: under mild regularity conditions (continuity, strict monotonicity), any such operation is topologically conjugate to ordinary addition.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> Multiplication is addition in disguise via the logarithm. This implies that, up to change of coordinates, there is essentially one continuous commutative associative binary operation on $\mathbb{R}$. The choice between additive coordinates (where the identity is 0) and multiplicative coordinates (where the identity is 1) is a choice of representation, not of structure.

## See also

- [Ordered group](https://en.wikipedia.org/wiki/Ordered_group) (Wikipedia)
- [Monoid](https://en.wikipedia.org/wiki/Monoid) (Wikipedia)
- [Principal homogeneous space](https://en.wikipedia.org/wiki/Principal_homogeneous_space) (Wikipedia)
- [Grothendieck group](https://en.wikipedia.org/wiki/Grothendieck_group) (Wikipedia)
- [Psychophysical Scaling](Psychophysical-Scaling.md)
- [Semiorder](Semiorder.md)

## References

1. <a name="cite_note-1">^</a> <sup>*[a](#cite_ref-1)* *[b](#cite_ref-1_1)* *[c](#cite_ref-1_2)* *[d](#cite_ref-1_3)*</sup> Krantz, D.H., Luce, R.D., Suppes, P. & Tversky, A. (1971). *Foundations of Measurement*, Vol. I. Academic Press. (Reprinted by Dover, 2007.)
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2)* *[b](#cite_ref-2_1)* *[c](#cite_ref-2_2)* *[d](#cite_ref-2_3)* *[e](#cite_ref-2_4)*</sup> Birkhoff, G. (1967). *Lattice Theory* (3rd ed.). American Mathematical Society.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Baer, R. (1929). Zur Einführung des Scharbegriffs. *Journal für die reine und angewandte Mathematik*, 160, 199–207.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Aczél, J. (1966). *Lectures on Functional Equations and Their Applications*. Academic Press.
