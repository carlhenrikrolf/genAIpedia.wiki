This article compares major theories of perceptual intensity by the algebraic structure each imposes on the sensation space and on the map from physical stimuli to sensations. It is divided into two parts. The first part contrasts *parameterization-based* theories — those that posit a particular functional form for the psychophysical function ψ: Φ → Ψ from physical stimulus to sensation, exemplified by the logarithmic theories descending from Fechner (1860)<sup><a name="cite_ref-3_0" href="#cite_note-3">[3]</a></sup> and the power-law theories descending from Stevens (1957)<sup><a name="cite_ref-24_0" href="#cite_note-24">[24]</a></sup> — by exhibiting them as different choices of group homomorphism between two ordered abelian groups. The second part covers *concatenation-based* theories descending from Helmholtz (1887)<sup><a name="cite_ref-4_0" href="#cite_note-4">[4]</a></sup>, Hölder (1901)<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup> and the representational measurement program of Krantz, Luce, Suppes & Tversky (1971)<sup><a name="cite_ref-6_0" href="#cite_note-6">[6]</a></sup>, which axiomatize the structure of the sensation space directly, via empirical operations such as binaural summation. Throughout, axioms are tied to specific experimental procedures where possible, and where the linkage is philosophical rather than experimental this is flagged explicitly.

The aim is a structural map: to display what each theory actually commits to, what it derives, and what data discriminate it from alternatives.

## A common algebraic base

All theories considered here share the following minimal commitments:

- A *physical stimulus space* Φ. For sensory continua such as sound intensity, luminance, mass, or vibration amplitude, Φ is taken to be the positive real numbers (0, ∞), with the structure of an ordered abelian group under multiplication: (Φ, ·, ≤). This structure is justified by the existence of physical operations (combining masses, multiplying acoustic powers, doubling current to a lamp) that have the algebraic form of multiplication. The Archimedean axiom — for any Φ₁, Φ₂ ∈ Φ, there exists a positive integer n such that Φ₁ⁿ > Φ₂ — is a consequence of (Φ, ·, ≤) ≅ (ℝ, +, ≤) via log, and is empirically uncontentious for physical magnitudes.

- A *sensation space* Ψ, with at least a total order ≾ representing the comparison "at least as intense as."

- A *psychophysical function* ψ: Φ → Ψ, monotonically increasing.

What is contested is (i) the full algebraic structure of Ψ beyond ≾, and (ii) the functional form of ψ. The remainder of the article turns on these two questions.

A useful piece of background mathematics is Hölder's theorem (1901)<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup>: any totally ordered Archimedean abelian group is order-isomorphic to a subgroup of (ℝ, +, ≤). This means that whenever sensations admit a total order, an associative commutative operation, and an Archimedean property, the sensation space embeds canonically into the real numbers under addition, with the embedding unique up to multiplication by a positive constant — a *ratio scale* in Stevens' (1946)<sup><a name="cite_ref-22_0" href="#cite_note-22">[22]</a></sup> terminology. The embedding is not an empirical claim about the world; it is a theorem about the consequences of the axioms. Whether the axioms hold is the empirical question.

A second useful background fact: as ordered abelian groups, (ℝ, +, ≤) and (ℝ⁺, ·, ≤) are isomorphic via exp/log. This means that any structure represented additively can be re-represented multiplicatively, and vice versa, without loss. Consequently, the difference between an "additive" sensation space and a "multiplicative" sensation space is a difference of *parameterization*, not of structure. This will matter substantially in Part I.

## Part I: Logarithmic versus power-law theories

### Fechner's framework

Fechner's *Elemente der Psychophysik* (1860)<sup><a name="cite_ref-3_1" href="#cite_note-3">[3]</a></sup> takes as empirical primitive the *just-noticeable difference* (JND): the smallest increment ΔΦ such that the stimulus Φ + ΔΦ is reliably distinguished from Φ in a forced-choice discrimination task. The JND is operationalized by a psychometric function — typically the increment yielding 75% correct in a two-alternative forced-choice task — and so is empirically grounded.

The framework rests on three commitments.

The first is *Weber's law* (Weber 1834), which states that the JND is proportional to the stimulus magnitude:

ΔΦ(Φ) = c · Φ

for some Weber constant c characteristic of the modality. This is an empirical claim, well supported in middle ranges of intensity for many modalities (sound intensity, weight, vibration), with systematic deviations near threshold and at very high intensities (Laming 1986)<sup><a name="cite_ref-7_0" href="#cite_note-7">[7]</a></sup>.

The second is *Fechner's postulate*: every JND corresponds to an equal increment in sensation. That is, if Φ and Φ + ΔΦ are one JND apart, then ψ(Φ + ΔΦ) − ψ(Φ) = Δψ is a constant independent of Φ. This is the key non-empirical commitment: it cannot be tested directly because Δψ is not observable independently of the postulate. Fechner defends it on logical-conceptual grounds — equal discriminability is the only naturalistic candidate for a unit of subjective magnitude — but this remains a postulate rather than a theorem (Stevens 1961 attacks it on precisely this point).
<sup><a name="cite_ref-25_0" href="#cite_note-25">[25]</a></sup>
The third is the *additivity of sensation*: counting JNDs from threshold yields a quantitative magnitude. This commits to (Ψ, +, ≤) being an ordered abelian group, with the + operation interpreted as "stacking equal sensation increments." The number of JNDs from threshold to Φ then defines ψ(Φ) up to choice of unit.

Combining Weber's law with Fechner's postulate gives, by integration:

ψ(Φ) = α · log(Φ/Φ₀)

where Φ₀ is the absolute threshold and α = 1/c is a modality-specific scaling constant.

Algebraically, ψ is a *group homomorphism* from (Φ, ·, ≤) — the multiplicative ordered group of physical stimuli — to (Ψ, +, ≤) — the additive ordered group of sensations:

ψ(Φ₁ · Φ₂) = ψ(Φ₁) + ψ(Φ₂).

The natural operation on Ψ is addition; the natural operation on Φ is multiplication; ψ links them.

The empirical commitments of Fechner's framework are: (a) Weber's law (testable, partially supported), (b) the JND psychometric function (testable, supported), and (c) Fechner's postulate (untestable in isolation; defended on logical-philosophical grounds).

### Stevens' framework

Stevens' (1957)<sup><a name="cite_ref-24_1" href="#cite_note-24">[24]</a></sup>, (1961)<sup><a name="cite_ref-25_1" href="#cite_note-25">[25]</a></sup>, (1975)<sup><a name="cite_ref-26_0" href="#cite_note-26">[26]</a></sup> *new psychophysics* takes as empirical primitives *magnitude estimation* and *magnitude production*. In magnitude estimation, the experimenter presents a standard stimulus assigned a numerical modulus (e.g., 100), and subjects assign numbers to subsequent stimuli proportional to their perceived magnitudes. In magnitude production, subjects adjust a stimulus to a specified numerical multiple of a standard ("make this twice as loud"). A related procedure is *cross-modality matching*: subjects equate sensations across modalities (e.g., adjust loudness to match the perceived heaviness of a weight).

Stevens' framework rests on two commitments.

The first is that magnitude estimates yield ratio-scale measurements of sensation: the resulting numbers are valid up to multiplication by a positive constant. This is an empirical claim that subjects can perform the task in a way consistent with ratio-scale structure — formally, that the sensation space (Ψ⁺, ·, ≤) is an ordered abelian group of positive multiplicative reals.

The second is the *direct-report assumption*: the number a subject produces in magnitude estimation is to be taken at face value as the ratio of sensation to standard. If a subject says a tone is "twice as loud" as the standard, then ψ(Φ_tone) = 2 · ψ(Φ_standard).

Together with the empirical observation that magnitude estimates fit power functions of physical intensity better than logarithms, this gives Stevens' law:

ψ(Φ) = k · Φ^β

with k a unit constant and β a modality-specific exponent (≈ 0.6 for loudness, ≈ 0.33 for brightness, ≈ 1 for line length).

Algebraically, ψ is a *group homomorphism* from (Φ, ·, ≤) to (Ψ⁺, ·, ≤):

ψ(Φ₁ · Φ₂) = ψ(Φ₁ · Φ₂) = k · (Φ₁ · Φ₂)^β = (1/k) · ψ(Φ₁) · ψ(Φ₂).

Up to a constant, both source and target are multiplicative ordered groups, and ψ raises to the β power.

The empirical commitments are: (a) ratio-scale validity of magnitude estimates (testable; see below), and (b) the direct-report assumption (testable; see below).

### Comparison

The pivotal observation is that the *underlying group structure* of Ψ is the same in both theories. Fechner takes Ψ to be additively parameterized, Stevens takes Ψ to be multiplicatively parameterized, but as ordered abelian groups (ℝ, +, ≤) ≅ (ℝ⁺, ·, ≤) via exp. So the structural disagreement is not at the level of "what kind of object Ψ is" — both are ordered abelian groups, both admit ratio-scale embedding into the reals — but at the level of *which group operation is empirically primary*.

This permits a clean re-parameterization. If Stevens' law holds, then defining ψ̃ = log ψ yields

ψ̃(Φ) = log k + β · log Φ,

so ψ̃ is a logarithmic function of Φ, plus a constant. Conversely, Fechner's law can be re-parameterized as exp ψ ∝ Φ^α, recovering a power-law form. This is a special case of the Mackay (1963) observation that Stevens' power law is mathematically derivable from a Weber-Fechner core under additional assumptions about how sensations compose. Stevens and Fechner do not, on the surface, contradict each other algebraically; they disagree about which procedure (discrimination versus magnitude estimation) accesses the "true" sensation operation.

The empirical question is therefore whether discrimination and magnitude estimation pick out the *same* sensation function up to re-parameterization. Three possibilities emerge:

(a) The procedures pick out the same function. Then Fechner's logarithmic form (in terms of his postulated additive Ψ) is mathematically the same as Stevens' power-law form (in terms of his postulated multiplicative Ψ), differing only by exp/log re-parameterization. The psychophysical function exists; both procedures access it.

(b) They pick out different functions. Then either the additive or the multiplicative parameterization is wrong, or both are; subjects access different structures in different procedures (a position consistent with Torgerson 1961 in reverse — Torgerson argued subjects access *one* structure and report ratios or differences according to instructions; the empirical contradiction would suggest two structures).

(c) Both procedures access the same underlying sensation function ψ but distort it via response-side processes. This is the Luce (2002, 2004) framework, in which observed magnitude estimates are mediated by a numeral-distortion function W: the report W(p) corresponds to true sensation ratio p. If W is the identity, Stevens' direct-report assumption holds. If W is a Prelec function W(p) = exp{−λ[−log p]^μ}, then the observed power-law fit reflects the composition ψ ∘ W rather than ψ alone.

Empirically, position (c) appears closest to correct. Steingrimsson & Luce (2005a, 2005b, 2006, 2007) found that the underlying sensation function ψ for loudness is approximately power-law for many subjects, while the numeral-distortion function W is power-or-Prelec rather than the identity. This means Stevens' direct-report assumption fails: the observed exponent in magnitude estimation is not the true ψ exponent. Reduction-invariance, the formal property that would force W to lie in the Prelec family, is rejected by Zimmer (2005) and Ellermeier & Faulhammer (2000), suggesting that even the Luce framework has the wrong functional form for W. The empirical situation as of the late 2010s (Luce 2012; Steingrimsson 2016) is that the cone structure of Ψ and its ratio-scale measurability are reasonably well established, but the *form* of ψ and the *form* of W remain contested.

A summary comparison is provided below. Both theories agree on the following: Φ has the structure of (ℝ⁺, ·, ≤); Ψ has the structure of an ordered abelian group; ψ: Φ → Ψ is a monotonic group homomorphism. They differ on the following: Fechner takes the empirical primitive to be discrimination (JND), uses Weber's law plus Fechner's postulate to derive ψ as a logarithm, and parameterizes Ψ additively. Stevens takes the empirical primitive to be magnitude estimation, assumes direct-report validity to obtain ψ as a power function, and parameterizes Ψ multiplicatively. Modern axiomatic work (Narens 1996)<sup><a name="cite_ref-14_0" href="#cite_note-14">[14]</a></sup>; Luce (2002)<sup><a name="cite_ref-9_0" href="#cite_note-9">[9]</a></sup>, (2004)<sup><a name="cite_ref-10_0" href="#cite_note-10">[10]</a></sup> treats Stevens' direct-report assumption as falsifiable rather than postulational, and finds it does not hold in the strict form; the cone structure of Ψ survives, but the link between Ψ and verbal numerical reports does not.

## Part II: Concatenation theories

The theories in Part I begin from a parameterization of ψ and seek empirical procedures that access it. The theories in Part II begin from the structure of Ψ itself, axiomatized in terms of an empirical concatenation operation, and derive the existence and uniqueness of ψ as a theorem.

### The general framework: extensive measurement

The setting is a structure ⟨Ψ, ≾, ⊕⟩ where Ψ is the set of perceived intensities, ≾ is the comparison relation, and ⊕ is an empirical *concatenation operation* — a procedure that takes two stimuli and produces a third whose perceived intensity is treated as the "combination" of the two. The operation is empirical: it must correspond to a physical procedure that subjects can perform or observe, not to an inferred mental composition.

The axioms (KLST 1971, vol. I, ch. 3) are:

(E1) *Weak order.* ≾ is reflexive, transitive, and total. *Operationalization*: subjects can compare any two stimuli for which is more intense, and the comparisons are consistent (allowing for noise). *Empirical status*: well supported as a first approximation; transitive violations occur near discrimination thresholds (semiorder structure, Luce 1956) but are negligible for stimuli well-separated in intensity.

(E2) *Associativity.* (a ⊕ b) ⊕ c ~ a ⊕ (b ⊕ c). *Operationalization*: the order in which three components are combined does not affect the perceived intensity. *Empirical status*: depends on the operation; for binaural summation, supported (Steingrimsson & Luce 2005a)<sup><a name="cite_ref-18_0" href="#cite_note-18">[18]</a></sup>.

(E3) *Monotonicity.* a ≾ b iff a ⊕ c ≾ b ⊕ c. *Operationalization*: adding the same component to two stimuli preserves their comparative intensity. *Empirical status*: supported in modalities where ⊕ is well-defined.

(E4) *Positivity.* a ⊕ b ≻ a (assuming b is not a null element). *Operationalization*: adding a non-trivial component strictly increases perceived intensity. *Empirical status*: supported, with the qualification that masking effects can produce apparent violations.

(E5) *Archimedean axiom.* For any a, b ∈ Ψ with both above threshold, there exists a positive integer n such that na ≻ b, where na = a ⊕ a ⊕ ... ⊕ a (n times). *Operationalization*: any sensation can be exceeded by repeated concatenation of any other above-threshold sensation. *Empirical status*: not directly testable, since it ranges over arbitrary integers; defended on the structural grounds that any finite sensation should be exceedable by enough copies of any other (Narens 1974 develops the alternative of dropping this).

When (E1)–(E5) hold, Hölder's theorem<sup><a name="cite_ref-5_2" href="#cite_note-5">[5]</a></sup> yields a function ψ: Ψ → (ℝ⁺, +, ≤) such that:

(R1) a ≾ b iff ψ(a) ≤ ψ(b),
(R2) ψ(a ⊕ b) = ψ(a) + ψ(b),

unique up to multiplication by a positive constant. This is a ratio-scale representation: ψ is determined by Ψ together with the choice of a unit.

The structure ⟨Ψ, ≾, ⊕⟩ is, in algebraic terms, an *Archimedean totally ordered cancellative commutative monoid* — equivalently, the positive cone of an Archimedean totally ordered abelian group. Sensations *add* under concatenation; differences and ratios are derived structures of the embedding into (ℝ, +, ≤) (see the Grothendieck-group construction in any standard algebra reference).

### Mass and physical concatenation

The cleanest case is the perception of mass via lifted weight. The concatenation operation ⊕ is *physical concatenation*: placing two weights on the same balance pan gives a combined weight equal in mass to the sum.

Empirical operationalization: subjects compare lifted weights (Stevens 1953; Eisler 1962), and the perception of the combination is consistent with the perception of each alone summed.
<sup><a name="cite_ref-23_0" href="#cite_note-23">[23]</a></sup>
(E2)–(E4) are inherited from physics: physical mass is associative, monotonic, and positive under combination. (E1) is verified via paired comparisons. The Archimedean property (E5) is uncontroversial.

The non-trivial empirical commitment is that perceived heaviness, as a function of physical mass, is consistent with extensive structure on Ψ. This was tested in early psychophysical work (Stevens 1953) and supported. The resulting Stevens' exponent for heaviness is approximately 1.45.

Mass is the historically foundational case because it bridges physical extensive measurement (which is uncontroversial — kilograms add) with perceptual measurement. The agreement between the two — that perceived heaviness is a power function of physical mass with an exponent close to 1 — was Stevens' original argument that the power law should be taken seriously.

### Loudness and binaural summation

For loudness, no physical concatenation of sensations is available (you cannot place two loudnesses on a balance), but a perceptual analogue exists: *binaural summation*. The concatenation operation ⊕ takes a sound presented to the left ear and a sound presented to the right ear, and produces the dichotic stimulus presented to both ears simultaneously. The perceived loudness of the dichotic stimulus is treated as a ⊕ b where a is the monaural loudness in the left ear and b is the monaural loudness in the right.

Operationalization: in a binaural summation experiment, subjects judge whether a dichotic stimulus is louder than a monaural reference, and so on, building up the structure ⟨Ψ_loud, ≾, ⊕_bin⟩ via direct comparison.

The key empirical question is whether (E2)–(E4) hold. (E2), associativity, is trivially satisfied because there are only two ears; the relevant test is whether the structure is *additive* in the sense of admitting a homomorphism into (ℝ⁺, +, ≤). This is tested via the *Thomsen condition* (Krantz et al. 1971, vol. I, ch. 6), a special case of double-cancellation in conjoint measurement: if (a₁, b₁) ~ (a₂, b₂) and (a₂, b₃) ~ (a₃, b₂), then (a₁, b₃) ~ (a₃, b₁), where (a, b) denotes the dichotic stimulus.

Steingrimsson & Luce (2005a)<sup><a name="cite_ref-18_1" href="#cite_note-18">[18]</a></sup>, (2005b)<sup><a name="cite_ref-19_0" href="#cite_note-19">[19]</a></sup> and Steingrimsson (2009)<sup><a name="cite_ref-16_0" href="#cite_note-16">[16]</a></sup> tested the Thomsen condition for loudness and brightness and found general support, with caveats about the difficulty of evaluating it. The Thomsen condition having held, additivity of binaural summation follows.

Additionally, Luce (2002)<sup><a name="cite_ref-9_1" href="#cite_note-9">[9]</a></sup> introduced the joint-presentation framework Ψ(x, u) where x is the left-ear stimulus and u the right-ear stimulus, with ψ(x, 0) and ψ(x, u) both being power functions of physical intensity, and tested production commutativity (the Narens 1996 axiom)<sup><a name="cite_ref-14_1" href="#cite_note-14">[14]</a></sup> and reduction invariance separately. Production commutativity holds; reduction invariance does not.

The conclusion for loudness is: ⟨Ψ_loud, ≾, ⊕_bin⟩ has the structure of an extensive measurement system, with binaural summation as the empirical concatenation operation, ratio-scale representation supported, and ψ approximately power-law in physical intensity. This is the most thoroughly worked-out case in the entire literature.

### Brightness and binocular summation

The brightness analogue is *binocular summation*: a stimulus presented to the left eye and a stimulus presented to the right eye combine (under certain viewing conditions) to a cyclopean percept whose brightness is treated as a ⊕ b for monocular brightnesses a, b.
<sup><a name="cite_ref-16_1" href="#cite_note-16">[16]</a></sup>
Operationalization is parallel to the binaural case (Steingrimsson 2009).

A complication absent from loudness: Steingrimsson (2009)<sup><a name="cite_ref-16_2" href="#cite_note-16">[16]</a></sup> found that *joint-presentation symmetry* — the requirement that left-eye and right-eye stimuli be interchangeable in the algebraic structure — was rejected for brightness. The two eyes are not behaviorally identical, presumably reflecting eye dominance and physiological asymmetries. The Thomsen condition still held, so the structure is additive, but the additive representation involves separate scales for the two eyes that are then combined.

The conclusion is: ⟨Ψ_bright, ≾, ⊕_binoc⟩ admits an additive representation, but with asymmetry between the two factors (eyes), which complicates the simple cone picture. The ratio-scale measurability of the cyclopean brightness scale survives.

### Empirical evaluation of concatenation axioms

The Steingrimsson & Luce program (2005–2009) constitutes the most systematic evaluation of extensive-measurement axioms in psychophysics. The pattern of results is:

The order axiom (E1) is uniformly supported.

Associativity and monotonicity (E2, E3) are supported where ⊕ is well-defined (mass, binaural loudness, binocular brightness).

The Thomsen condition, which establishes additive conjoint structure for the joint-presentation framework, is generally supported but more difficult to evaluate than simpler axioms; some authors (Luce 2008) have proposed replacements such as conjoint commutativity (Falmagne 1976).

Production commutativity — the Narens (1996) axiom requiring that order of ratio adjustments not affect outcome — is supported.

Multiplicativity (Narens' stronger axiom, requiring the direct-report assumption) is *not* supported (Ellermeier & Faulhammer 2000)<sup><a name="cite_ref-1_0" href="#cite_note-1">[1]</a></sup>.

Reduction invariance (Luce's stronger axiom, forcing W to lie in the Prelec family) is *not* supported (Zimmer 2005)<sup><a name="cite_ref-29_0" href="#cite_note-29">[29]</a></sup>.

The synthesis suggests that the cone structure of Ψ and its ratio-scale measurability are well established for loudness and brightness, but the link between Ψ and verbal numerical reports is broken: subjects' magnitude estimates are systematically distorted relative to the underlying scale.

## Synthesis: Parts I and II together

Parts I and II address logically distinct questions, although these have historically been entangled.

Part I asks: given that Ψ has *some* algebraic structure, what is the form of ψ: Φ → Ψ? Both Fechner's logarithm and Stevens' power are answers to this question, differing in choice of empirical primitive (discrimination vs. magnitude estimation) and in choice of parameterization for Ψ (additive vs. multiplicative).

Part II asks: what algebraic structure does Ψ have? The answer, derived from concatenation operations (mass, binaural loudness, binocular brightness) and the axioms of extensive measurement, is that Ψ is the positive cone of an Archimedean totally ordered abelian group — equivalently, an Archimedean cancellative commutative monoid with order-compatible operation — represented by Hölder's theorem as a subset of (ℝ⁺, +, ≤) with a ratio-scale unit.

The two parts together give a complete picture for modalities where a concatenation operation exists: Ψ is a specific algebraic object (an extensive structure → ratio scale), and ψ has a specific form (approximately power-law, with a numeral-distortion W mediating verbal reports). The Stevens-Fechner controversy resolves into the observation that both were correct about parts of this picture and wrong about parts: Fechner correctly identified discrimination as a route to the structure but incorrectly committed to logarithmic ψ; Stevens correctly identified ratio-scale measurability and approximately-power-law ψ, but incorrectly assumed numerical reports access ψ directly.

For modalities where no concatenation operation exists (color, timbre, valence), the apparatus of Part II does not apply, and the question of Ψ's structure becomes much harder. This is a central limitation of the framework discussed below.

## Limits and open questions

Three limitations warrant explicit acknowledgement.

First, the Archimedean axiom is not directly testable in any modality. Narens (1974)<sup><a name="cite_ref-13_0" href="#cite_note-13">[13]</a></sup> showed that representation theorems can be proved for non-Archimedean extensive structures, embedding into nonstandard models of the reals; but the Archimedean axiom is the standard assumption and is defended on structural grounds (any finite sensation should be exceedable by repeated concatenation of any other) rather than on direct empirical evidence.

Second, the framework requires an empirical concatenation operation. For loudness (binaural), brightness (binocular), and mass (physical), this is straightforward. For pitch, color, taste quality, vowel perception, and emotional valence, it is not. Without a concatenation operation, one cannot derive Ψ's structure from extensive-measurement axioms; alternative routes — conjoint measurement (KLST vol. I, ch. 6), bisection structures, dissimilarity-based Fechnerian scaling (Dzhafarov & Colonius 2006), or Riemannian/metric approaches as in Resnikoff's (1974) treatment of color — must be used. These routes typically yield interval scales rather than ratio scales, and rely on weaker structural assumptions.

Third, the empirical findings indicate that even where the structure of Ψ is well-established, the link between Ψ and behavioral reports is mediated by a numeral-distortion function W that is not the identity and not adequately captured by the Prelec family. This means that magnitude estimation does not deliver direct measurements of sensation: it delivers measurements of W ∘ ψ. Disentangling the two requires multiple independent procedures (joint presentations, ratio productions, cross-modality matching) and converging-evidence arguments rather than direct measurement.

A fourth and more philosophical limitation: the framework treats sensation as unidimensional within a modality. For modalities that are intrinsically multidimensional (color, timbre, valence-arousal, the affective-sensory components of pain), unidimensional extensive structure is at best the structure of a single component along with the question of how components combine. The full algebraic theory for such cases has not been worked out and may require structures (convex spaces, simplexes, fiber bundles) not present in the classical KLST framework.

## References

1. <a name="cite_note-1" href="#cite_ref-1_0">^</a> Ellermeier, W. & Faulhammer, G. (2000). Empirical evaluation of axioms fundamental to Stevens's ratio-scaling approach: I. Loudness production. *Perception & Psychophysics* 62: 1505–1511.
2. <a name="cite_note-2">^</a> Falmagne, J.-C. (1985). *Elements of Psychophysical Theory*. Oxford University Press.
3. <a name="cite_note-3">^</a> <sup>*[a](#cite_ref-3_0)* *[b](#cite_ref-3_1)*</sup> Fechner, G. T. (1860). *Elemente der Psychophysik*. Breitkopf & Härtel.
4. <a name="cite_note-4" href="#cite_ref-4_0">^</a> Helmholtz, H. von (1887). *Zählen und Messen Erkenntnistheoretisch Betrachtet*. Philosophische Aufsätze Eduard Zeller gewidmet, Leipzig.
5. <a name="cite_note-5" href="#cite_ref-5_0">^</a> <sup>*[a](#cite_ref-5_1)* *[b](#cite_ref-5_2)*</sup> Hölder, O. (1901). Die Axiome der Quantität und die Lehre vom Mass. *Berichte über die Verhandlungen der Königlich Sächsischen Gesellschaft der Wissenschaften zu Leipzig, Mathematisch-Physische Classe* 53: 1–64.
6. <a name="cite_note-6" href="#cite_ref-6_0">^</a> Krantz, D. H., Luce, R. D., Suppes, P., & Tversky, A. (1971). *Foundations of Measurement, Volume I: Additive and Polynomial Representations*. Academic Press.
7. <a name="cite_note-7" href="#cite_ref-7_0">^</a> Laming, D. (1986). *Sensory Analysis*. Academic Press.
8. <a name="cite_note-8">^</a> Luce, R. D. (1956). Semiorders and a theory of utility discrimination. *Econometrica* 24: 178–191.
9. <a name="cite_note-9" href="#cite_ref-9_0">^</a> <sup>*[a](#cite_ref-9_1)*</sup> Luce, R. D. (2002). A psychophysical theory of intensity proportions, joint presentations, and matches. *Psychological Review* 109: 520–532.
10. <a name="cite_note-10" href="#cite_ref-10_0">^</a> Luce, R. D. (2004). Symmetric and asymmetric matching of joint presentations. *Psychological Review* 111: 446–454.
11. <a name="cite_note-11" href="#cite_ref-11_0">^</a> Luce, R. D. (2012). Torgerson's conjecture and Luce's magnitude production representation imply an empirically false property. *Journal of Mathematical Psychology* 56: 176–178.
12. <a name="cite_note-12" href="#cite_ref-12_0">^</a> Mackay, D. M. (1963). Psychophysics of perceived intensity: a theoretical basis for Fechner's and Stevens' laws. *Science* 139: 1213–1216.
13. <a name="cite_note-13" href="#cite_ref-13_0">^</a> Narens, L. (1974). Measurement without Archimedean axioms. *Philosophy of Science* 41: 374–393.
14. <a name="cite_note-14" href="#cite_ref-14_0">^</a> <sup>*[a](#cite_ref-14_1)*</sup> Narens, L. (1996). A theory of ratio magnitude estimation. *Journal of Mathematical Psychology* 40: 109–129.
15. <a name="cite_note-15" href="#cite_ref-15_0">^</a> Resnikoff, H. L. (1974). Differential geometry and color perception. *Journal of Mathematical Biology* 1: 97–131.
16. <a name="cite_note-16" href="#cite_ref-16_0">^</a> <sup>*[a](#cite_ref-16_1)* *[b](#cite_ref-16_2)*</sup> Steingrimsson, R. (2009). Evaluating a model of global psychophysical judgments for brightness: I. Behavioral properties of summations and productions. *Attention, Perception, & Psychophysics* 71: 1916–1930.
17. <a name="cite_note-17" href="#cite_ref-17_0">^</a> Steingrimsson, R. (2016). Subjective intensity: behavioral laws, numerical representations, and behavioral predictions in Luce's model of global psychophysics. *Journal of Mathematical Psychology* 75: 205–217.
18. <a name="cite_note-18" href="#cite_ref-18_0">^</a> <sup>*[a](#cite_ref-18_1)*</sup> Steingrimsson, R. & Luce, R. D. (2005a). Evaluating a model of global psychophysical judgments: I. Behavioral properties of summations and productions. *Journal of Mathematical Psychology* 49: 290–306.
19. <a name="cite_note-19" href="#cite_ref-19_0">^</a> Steingrimsson, R. & Luce, R. D. (2005b). Evaluating a model of global psychophysical judgments: II. Behavioral properties linking summations and productions. *Journal of Mathematical Psychology* 49: 308–319.
20. <a name="cite_note-20" href="#cite_ref-20_0">^</a> Steingrimsson, R. & Luce, R. D. (2006). Empirical evaluation of a model of global psychophysical judgments: III. A form for the psychophysical function and intensity filtering. *Journal of Mathematical Psychology* 50: 15–29.
21. <a name="cite_note-21" href="#cite_ref-21_0">^</a> Steingrimsson, R. & Luce, R. D. (2007). Empirical evaluation of a model of global psychophysical judgments: IV. Forms for the weighting function. *Journal of Mathematical Psychology* 51: 29–44.
22. <a name="cite_note-22" href="#cite_ref-22_0">^</a> Stevens, S. S. (1946). On the theory of scales of measurement. *Science* 103: 677–680.
23. <a name="cite_note-23" href="#cite_ref-23_0">^</a> Stevens, S. S. (1953). On the brightness of lights and the loudness of sounds. *Science* 118: 576.
24. <a name="cite_note-24" href="#cite_ref-24_0">^</a> <sup>*[a](#cite_ref-24_1)*</sup> Stevens, S. S. (1957). On the psychophysical law. *Psychological Review* 64: 153–181.
25. <a name="cite_note-25" href="#cite_ref-25_0">^</a> <sup>*[a](#cite_ref-25_1)*</sup> Stevens, S. S. (1961). To honor Fechner and repeal his law. *Science* 133: 80–86.
26. <a name="cite_note-26" href="#cite_ref-26_0">^</a> Stevens, S. S. (1975). *Psychophysics: Introduction to its Perceptual, Neural, and Social Prospects*. Wiley.
27. <a name="cite_note-27" href="#cite_ref-27_0">^</a> Torgerson, W. S. (1961). Distances and ratios in psychological scaling. *Acta Psychologica* 19: 201–205.
28. <a name="cite_note-28" href="#cite_ref-28_0">^</a> Weber, E. H. (1834). *De pulsu, resorptione, auditu et tactu: Annotationes anatomicae et physiologicae*. Koehler.
29. <a name="cite_note-29" href="#cite_ref-29_0">^</a> Zimmer, K. (2005). Examining the validity of numerical ratios in loudness fractionation. *Perception & Psychophysics* 67: 569–579.
