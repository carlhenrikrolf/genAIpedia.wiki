# Semiorder

A **semiorder** is a type of binary relation that captures the idea of preference or ordering with a discrimination threshold. Introduced by Luce in 1956, semiorders formalise the observation that a decision-maker or perceptual system may be unable to distinguish between options that differ by less than some threshold, while still maintaining a transitive strict preference for sufficiently different options.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup>

## Definition

A semiorder on a set $S$ is an irreflexive binary relation $\succ$ satisfying two additional axioms:

**Ferrers condition.** For all $a, b, c, d \in S$:

$$a \succ b \text{ and } c \succ d \implies a \succ d \text{ or } c \succ b$$

**Semitransitivity.** For all $a, b, c, d \in S$:

$$a \succ b \text{ and } b \succ c \implies a \succ d \text{ or } d \succ c$$

A relation satisfying irreflexivity and the Ferrers condition alone is an **interval order**. Adding the semitransitivity axiom gives a semiorder. Every total (strict) order is a semiorder, but not every semiorder is a total order.<sup><a name="cite_ref-1_1" href="#cite_note-1">[1]</a></sup>

## Properties

### Transitivity of strict preference

The strict preference relation $\succ$ in a semiorder is transitive: if $a \succ b$ and $b \succ c$, then $a \succ c$. This follows from the semiorder axioms.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> Together with irreflexivity, this makes $\succ$ a strict partial order.

### Intransitivity of indifference

The **indifference relation** $\sim$, defined as $a \sim b$ if and only if neither $a \succ b$ nor $b \succ a$, is reflexive and symmetric but in general **not transitive**. One can have $a \sim b$ and $b \sim c$ but $a \succ c$. This intransitivity of indifference is the defining characteristic of semiorders and reflects the idea of a discrimination threshold: $a$ and $b$ may be too close to tell apart, and likewise $b$ and $c$, but $a$ and $c$ are sufficiently different to be discriminated.<sup><a name="cite_ref-1_2" href="#cite_note-1">[1]</a></sup>

### The weak relation

The weak relation $\succcurlyeq$, defined as $a \succcurlyeq b$ if and only if not $b \succ a$, is total (for any $a, b$, either $a \succcurlyeq b$ or $b \succcurlyeq a$) and reflexive. However, $\succcurlyeq$ is **not transitive** in a semiorder. Its symmetric part is the indifference relation $\sim$, whose intransitivity prevents $\succcurlyeq$ from being a total preorder.

## Representation theorem

The central result in the theory of semiorders is the representation theorem:<sup><a name="cite_ref-1_3" href="#cite_note-1">[1]</a></sup><sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup>

**Theorem (Luce, 1956; Scott & Suppes, 1958).** A finite semiorder $(S, \succ)$ can be represented by a real-valued function $u : S \to \mathbb{R}$ and a constant $\delta > 0$ such that:

$$a \succ b \iff u(a) > u(b) + \delta$$

That is, each element has a "true" value, but two elements can only be discriminated when their values differ by more than the threshold $\delta$. The indifference relation then corresponds to $|u(a) - u(b)| \leq \delta$.

The uniqueness of this representation is weaker than for total orders: the function $u$ is unique up to a more restricted class of transformations than the full monotone group.

## Relation to interval orders

If the constant threshold $\delta$ is replaced by a variable threshold $\delta(b)$ that depends on the element being compared against, the representation becomes:

$$a \succ b \iff u(a) > u(b) + \delta(b)$$

This corresponds to an **interval order** rather than a semiorder.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> Equivalently, in an interval order each element $a$ is associated with an interval $[u(a), u(a) + \delta(a)]$, and $a \succ b$ if and only if the interval for $a$ lies entirely above the interval for $b$. A semiorder is the special case where all intervals have the same length.

The variable-threshold generalisation is more realistic for psychophysics, where Weber's law predicts that the just noticeable difference grows with stimulus magnitude.

## Applications in psychophysics

Semiorders were introduced to formalise the structure of **just noticeable difference (JND)** experiments.<sup><a name="cite_ref-1_4" href="#cite_note-1">[1]</a></sup> In a typical JND experiment, a subject compares two stimuli and reports which is greater. The relation "stimulus $a$ is judged greater than stimulus $b$" naturally has the semiorder structure: strict judgments are transitive, but the range of stimuli judged "about the same" can form intransitive chains.

In the Thurstonian framework ([Wikipedia](https://en.wikipedia.org/wiki/Thurstonian_model)), each stimulus evokes a random variable on an internal continuum, and the subject's judgment is a noisy comparison. The semiorder corresponds to the case where judgments are deterministic given the internal representation, but the representation has a fixed discrimination threshold.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup>

## See also

- [Interval order](https://en.wikipedia.org/wiki/Interval_order) (Wikipedia)
- [Partially ordered set](https://en.wikipedia.org/wiki/Partially_ordered_set) (Wikipedia)
- [Psychophysical Scaling](Psychophysical-Scaling.md)

## References

1. <a name="cite_note-1">^</a> <sup>*[a](#cite_ref-1)* *[b](#cite_ref-1_1)* *[c](#cite_ref-1_2)* *[d](#cite_ref-1_3)* *[e](#cite_ref-1_4)*</sup> Luce, R.D. (1956). Semiorders and a Theory of Utility Discrimination. *Econometrica*, 24(2), 178–191.
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2)* *[b](#cite_ref-2_1)*</sup> Scott, D. & Suppes, P. (1958). Foundational Aspects of Theories of Measurement. *Journal of Symbolic Logic*, 23(2), 113–128.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Fishburn, P.C. (1985). *Interval Orders and Interval Graphs*. Wiley.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Pirlot, M. & Vincke, P. (1997). *Semiorders: Properties, Representations, Applications*. Kluwer.
