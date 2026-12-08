**Torgerson's conjecture** is a proposal in [psychophysics](https://en.wikipedia.org/wiki/Psychophysics) (Wikipedia), due to Warren S. Torgerson, that when an observer compares two stimuli differing along a perceptual dimension (such as loudness or brightness) the observer apprehends only a *single* quantitative relation between them. Whether that relation is "really" a subjective **ratio** or a subjective **difference** cannot, on this view, be settled empirically: the observer reports a ratio when asked for a ratio and a difference when asked for a difference, but the underlying psychological act is the same in both cases.<sup><a name="cite_ref-1_0" href="#cite_note-1">[1]</a></sup>

The conjecture stands at the centre of a long controversy over whether [Stanley Smith Stevens](https://en.wikipedia.org/wiki/Stanley_Smith_Stevens)'s (Wikipedia) direct-scaling methods measure sensation on a genuine [ratio scale](https://en.wikipedia.org/wiki/Level_of_measurement) (Wikipedia) rather than a merely interval (logarithmic) one.<sup><a name="cite_ref-2_0" href="#cite_note-2">[2]</a></sup> The debate has run from the 1950s to the present, moving from informal observation, through [axiomatic measurement theory](https://en.wikipedia.org/wiki/Theory_of_conjoint_measurement) (Wikipedia), to recent non-symbolic learning experiments that appear to refute the conjecture in at least some tasks.

## Statement

### Informal version

Torgerson (1961) examined experiments using "distance" methods (equisection, equal-appearing intervals) and "ratio" methods (fractionation, magnitude estimation) on the same stimuli, and concluded that the data were consistent with the observer perceiving only one quantitative relation between a pair of stimuli. This relation is in itself neither a ratio nor a difference—those belong to the formal number system—and the observer interprets it as whatever the instructions require, even compromising between the two under anchoring manipulations.<sup><a name="cite_ref-1_1" href="#cite_note-1">[1]</a></sup>

### Formal version

Louis Narens argued that the conjecture is often stated imprecisely, and that two distinct claims are commonly conflated:<sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup>

1. A claim about **4-ary relations**: that judgments of equal ratios coincide with judgments of equal differences (the ordering of pairs-of-pairs is the same under both instructions).
2. A claim about **2-ary relations** (Narens' preferred reading of the conjecture proper): for any stimuli $x$ and $y$, the relation "the judged ratio of $y$ to $x$ is $p$" is *the same relation* as "the judged difference between $x$ and $y$ is $q$" for an appropriate $q$.

The connection to scale type is that a ratio interpretation makes subjective magnitudes obey the multiplicative commutative group, while a difference interpretation makes them obey the additive commutative group. Because the map $t \mapsto \log t$ converts one group into the other, a single body of judgments can usually be represented either way: if $\psi$ is a "ratio" scale of sensation, then

```math
\psi'(x) = a\,\log \psi(x) + b \quad (a>0)
```

is an equally adequate "difference" scale. No purely behavioural test distinguishes the two without further assumptions.<sup><a name="cite_ref-2_2" href="#cite_note-2">[2]</a></sup>

## Historical origins

The puzzle predates Torgerson by nearly a century. The Belgian physicist Joseph Plateau (1872) gave eight artists a black disk and a white disk and asked each to paint a grey "midway" between them; the resulting greys were nearly identical across very different illuminations. Plateau read this as constancy of subjective *ratios* and derived a power law, but the experiment cannot show whether the artists equalised ratios or differences—Plateau himself noted that he had merely postulated the constancy of ratios rather than of differences.<sup><a name="cite_ref-2_3" href="#cite_note-2">[2]</a></sup>

Torgerson (1961) drew on bisection and fractionation data from Garner (1954) and on scaling work by Ekman and colleagues. A recurring fact crystallised the conjecture: when subjects bisect an interval under "ratio" instructions and under "difference" instructions, the two resulting scales are typically related logarithmically—exactly as they would be if subjects performed the same operation in both cases and the experimenter merely relabelled it. Pfanzagl (1968) summarised this as the natural explanation that subjects are unable to distinguish arithmetic from geometric bisection.<sup><a name="cite_ref-2_4" href="#cite_note-2">[2]</a></sup>

## The classical case for a single operation

During the 1970s and 1980s the [information-integration / functional-measurement](https://en.wikipedia.org/wiki/Information_integration_theory) (Wikipedia) programme associated with Norman Anderson and Michael Birnbaum supplied the strongest classical support. Subjects judged "ratios" and "differences" of the same stimulus pairs, and the responses were modelled to see whether one or two operations were required.

Birnbaum and Elmasian (1977) reported that loudness "ratios" and "differences" involve the same psychophysical operation,<sup><a name="cite_ref-3_0" href="#cite_note-3">[3]</a></sup> and Mellers, Davis and Birnbaum (1984) concluded that the weight of evidence supports one operation for ratios and differences of heaviness.<sup><a name="cite_ref-4_0" href="#cite_note-4">[4]</a></sup> Reviewing this body of work across heaviness, darkness, loudness, pitch, sweetness, line length and judged distances between cities, Morton and colleagues note that no clear consensus emerged, but that the majority of studies favoured a *single* comparative operation—most often the **difference** rather than the ratio.<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup>

## The axiomatic turn

A second phase reframed the question using [representational measurement theory](https://en.wikipedia.org/wiki/Level_of_measurement) (Wikipedia). Narens (1996) axiomatised Stevens' magnitude methods *without* assuming that subjects report sensations veridically, and isolated two testable behavioural conditions on magnitude *productions*:<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup>

* **Commutativity**: producing a stimulus "twice as loud, then three times as loud" should match "three times, then twice." If commutativity holds, a ratio scale of the sensation *exists in principle*.
* **Multiplicativity**: doubling then tripling should match a single $\times 6$ production. If multiplicativity also holds, the *numerals* the subject uses can be read as the numbers they name.

Narens, and later R. Duncan Luce, allowed that a subject might apply a single internal operation but then *distort the numerals* through a function—written $W$ in Luce's global-psychophysics theory, where a subjective intensity $\psi$ and the numeral distortion $W$ enter the representation separably. Setting $W$ to the identity means direct numerical ratio judgments are veridical; a non-identity $W$ means they are systematically misrepresented.<sup><a name="cite_ref-7_0" href="#cite_note-7">[7]</a></sup>

```mermaid
flowchart TD
    A["Magnitude-production data"] --> B{"Commutativity holds?"}
    B -- "yes" --> C["A ratio scale of sensation exists in principle"]
    B -- "no" --> X["No ratio-scale representation"]
    C --> D{"Multiplicativity holds?"}
    D -- "yes" --> E["Numerals = numbers (W is the identity)"]
    D -- "no" --> F["Numerals are distorted (W is non-identity)"]
```

Across modalities the empirical pattern is that **commutativity tends to hold but multiplicativity tends to fail**, implying that a ratio scale exists yet the numerals subjects use are not veridical numbers.<sup><a name="cite_ref-8_0" href="#cite_note-8">[8]</a></sup>

## Empirical tests by modality

The axiomatic conditions, and the older one-operation-versus-two question, have been tested across many continua—most of them beyond vision. In the table, "Supports" means the data are compatible with a single underlying operation or with a ratio scale's existence (commutativity); "Challenges" flags either numeral distortion (multiplicativity failures) or direct evidence for two operations.

| Study | Modality | Paradigm | Key finding | Bearing |
|---|---|---|---|---|
| Birnbaum & Elmasian (1977)<sup><a name="cite_ref-3_1" href="#cite_note-3">[3]</a></sup> | Loudness | Ratio vs difference judgments | One operation for both | Supports |
| Mellers, Davis & Birnbaum (1984)<sup><a name="cite_ref-4_1" href="#cite_note-4">[4]</a></sup> | Heaviness | Functional measurement | One operation ("difference") | Supports |
| Ellermeier & Faulhammer (2000)<sup><a name="cite_ref-8_1" href="#cite_note-8">[8]</a></sup> | Loudness | Ratio production (×2, ×3) | Commutativity mostly held; multiplicativity violated in ~94% of tests | Mixed |
| Zimmer (2005)<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> | Loudness | Fractionation | Commutativity held; multiplicativity violated (~89%) | Mixed |
| Steingrimsson & Luce (2005–2007)<sup><a name="cite_ref-10_0" href="#cite_note-10">[10]</a></sup> | Loudness | Global-psychophysics axioms | $W$ non-linear; separable $\psi$/$`W`$ model | Numeral distortion |
| Augustin & Maier (2008)<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup> | Area | Ratio production | Monotonicity / commutativity / multiplicativity tested | Mixed |
| Kattner & Ellermeier (2014)<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> | Pitch | Fractionation of intervals | Violations ~22% (comm.), ~33% (mult.) | Mixed |
| Birkenbusch et al. (2015)<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> | Duration | "Octuplicate" axiom tests | Ratio properties of time tested | Mixed |
| Masin (2013)<sup><a name="cite_ref-14_0" href="#cite_note-14">[14]</a></sup> | Length, brightness | Functional + chronometric | Counting (length) or difference (brightness) used under ratio instructions | Supports single op.; denies veridical ratios |
| Ellermeier, Kattner & Raum (2021)<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup> | Loudness × brightness | Cross-modal commutativity | Commutativity mostly held; multiplicativity violated ~half | Mixed; common scale across modalities |
| Grace, Morton, Ward, Wilson & Kemp (2018)<sup><a name="cite_ref-16_0" href="#cite_note-16">[16]</a></sup> | Brightness, numerosity, area | Non-symbolic implicit learning | Both ratios *and* differences learned and predictive | Challenges |
| Morton, Grice, Kemp & Grace (2024)<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup> | Brightness, line length | Non-symbolic learning of big/small ratios & differences | Three distinct operations learnable | Challenges |

Commutativity is robust across loudness, pitch, duration, area and cross-modal matches, supporting the *existence* of a ratio scale; multiplicativity is widely violated, implying that subjects' numerals are not veridical numbers.<sup><a name="cite_ref-8_2" href="#cite_note-8">[8]</a></sup>

## Luce's (2012) argument that the conjecture is false

Luce argued that Torgerson's conjecture is probably false. The argument is conditional. Accepting Luce's separable magnitude-production representation (sensation $\psi$ and numeral distortion $W$) and combining it with Torgerson's conjecture, applied to equisection and fractionation, forces $W$ to be the **identity** function. But empirical axiom tests indicate that $W$ is non-linear. By [modus tollens](https://en.wikipedia.org/wiki/Modus_tollens) (Wikipedia), if the representation holds and $W \neq \mathrm{identity}$, the conjecture must be false; a secondary note framed this as Torgerson's conjecture together with Luce's representation implying an empirically false property.<sup><a name="cite_ref-17_0" href="#cite_note-17">[17]</a></sup>

The disproof is therefore only as secure as the assumed representation. A non-identity $W$ does not by itself show that observers distinguish ratios from differences; it shows that their *numerals* are distorted. One can hold a single-operation view while accepting numeral distortion—indeed Masin's reading is that intensive judgments rest on a single difference operation plus auxiliary processes, which is closer to Torgerson than to a clean refutation.<sup><a name="cite_ref-14_1" href="#cite_note-14">[14]</a></sup> The result is best read as showing the conjecture inconsistent with *veridical ratio production* under Luce's model, not as a model-free empirical refutation.

> Note on sourcing: the secondary literature consistently attributes the "$`W`$ must be identity" argument to *Luce (2012)*, but the present article could not independently verify that note's exact venue and pagination; it is reported but not first-hand-verified.

## The non-symbolic challenge

The most direct modern attack comes from Randolph Grace and colleagues at the University of Canterbury. Reasoning that the perceptual system evolved long before mathematics, they removed numbers from the task entirely. Observers viewed a pair of stimuli (line lengths; circular disks varying in brightness, in number of dots, or in area) and indicated a comparison by clicking on a horizontal bar; feedback was a coloured oval whose position along the bar was set by the difference or the ratio of the stimulus values, with no instruction ever mentioning "ratio" or "difference."<sup><a name="cite_ref-16_1" href="#cite_note-16">[16]</a></sup>

* Grace et al. (2018) found that observers learned to produce *both* ratios and differences, and that the *untrained* relation predicted significant variance in roughly half of individual cases—evidence that the system computes both. They concluded that, for their task, Torgerson's conjecture is false, and proposed that the perceptual system may represent an algebraic [field](https://en.wikipedia.org/wiki/Field_(mathematics)) (Wikipedia)—the abstract structure that generalises the symmetries of arithmetic, with both an additive and a multiplicative operation.<sup><a name="cite_ref-16_2" href="#cite_note-16">[16]</a></sup>
* A follow-up characterised the paradigm as a non-symbolic "artificial algebra," analogous to the artificial-grammar paradigm, in which the operation underlying responding is inferred from training on algebraic combinations of magnitudes.<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup>
* Morton et al. (2024) added that ratios come in two forms—the "big" ratio (larger ÷ smaller, bounded below by 1) and the "small" ratio (smaller ÷ larger, bounded between 0 and 1)—which are multiplicative inverses but have different set structures, giving *three* candidate operations; subjects learned all three, with an overall predisposition toward differences.<sup><a name="cite_ref-5_2" href="#cite_note-5">[5]</a></sup>

Because the task contains no numerals, there is nothing for the distortion function $W$ to act on, so finding two (or three) independently learnable operations is difficult to reconcile with a strict single-relation view. The standing caveat is scope: the claim is explicitly "as applied to our task," an implicit perceptual-learning paradigm distinct from the explicit numerical tasks Torgerson discussed.

## Task instructions and the accessibility of ratios

A recurring theme across the experimental literature, and the most direct evidence on how comparison is *experienced*, concerns what observers are actually asked to do and how readily they can do it.

In Stevens' magnitude estimation a reference stimulus (the modulus) is assigned an arbitrary number—commonly $10$—and the observer assigns numbers to test stimuli in proportion: a stimulus judged ten times as bright should receive $100$, one a tenth as bright should receive $1$. The procedure thus *requires* the observer to think in ratios.<sup><a name="cite_ref-19_0" href="#cite_note-19">[19]</a></sup> Fractionation asks the observer to adjust a stimulus until it is, say, half as loud; category and equisection methods ask for ratings on an ordinal scale or for equal-appearing steps; difference methods ask directly for the size of a difference. The non-symbolic procedure of Grace and colleagues, by contrast, gives no numerical or relational instruction at all and conveys the target operation only through feedback.<sup><a name="cite_ref-16_3" href="#cite_note-16">[16]</a></sup>

Several lines of evidence suggest that explicit ratio judgments are difficult and may not reflect a directly experienced relation. Mertens, Mertens and Lerche (2021) argued that participants misunderstand the asymmetry of the magnitude-estimation response scale; when a "unidirectional" method that does not require thinking in ratios was used instead, the brightness function became approximately *linear* rather than the usual compressive power function, suggesting that the canonical power law is partly an artefact of the difficulty of ratio judgment. They also note that category scaling, which asks only for ordered ratings, generally does not yield a power function at all.<sup><a name="cite_ref-19_1" href="#cite_note-19">[19]</a></sup> Consistent with this, Masin's chronometric analysis indicated that observers instructed to evaluate ratios in fact *counted* (for line length) or evaluated *differences* (for brightness), rather than reading off a ratio directly.<sup><a name="cite_ref-14_2" href="#cite_note-14">[14]</a></sup>

These observations are usually interpreted through **two-stage models** of magnitude judgment, in which a sensory or perceptual stage transforms physical intensity into an internal magnitude, and a separate response stage maps that magnitude onto a number. Attneave and, later, Shepard advanced such models, and the separable $\psi$/$`W`$ representation of Luce and Narens is a formal version of the same idea.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup><sup><a name="cite_ref-7_1" href="#cite_note-7">[7]</a></sup> On this picture the operation that combines magnitudes may be computed at a stage that is not itself available to introspection, with only the (distorted) numerical output reaching report—which would reconcile the non-symbolic evidence for two operations with the impression that comparison feels like a single act.

A natural way to pose the underlying structural question is whether experienced intensity has the form of a one-operation **group** (or, since intensities are non-negative and lack inverses, a weaker ordered monoid or positive cone) or of a two-operation field. The explicit *field* hypothesis is due to Grace and colleagues and is inferred from behaviour;<sup><a name="cite_ref-16_4" href="#cite_note-16">[16]</a></sup> the contrast with a group structure is a natural rendering of Torgerson's single-relation claim but does not, in those terms, appear to be standard usage in the psychophysical literature. The question connects to a broader structuralist programme that treats the mathematical form of a quality space—its order, metric, zero points and boundedness—as an empirical target in its own right.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup><sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> One asymmetry often noted informally is also a formal property of the ratio scales Stevens posited: such a scale has a *fixed, intrinsic zero* (a meaningful "no sensation") but only an *arbitrary unit*, since multiplying the whole scale by a positive constant changes nothing. The modulus in magnitude estimation is exactly such an externally imposed unit, which is consistent with there being no intrinsic "unit intensity" given in experience.<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup>

## Modality and scale-type dependence

Whether the conjecture holds appears to depend on the kind of continuum, and two related distinctions recur.

**Extensive versus intensive.** Masin and colleagues proposed that differences can always be computed, but that ratio judgments are genuinely available only for *extensive* dimensions—those with concatenation and a natural zero, such as line length—and not for *intensive* ones (brightness, loudness, heaviness). On this view, apparent ratio judgments of intensive magnitudes are difference judgments in disguise, which is consistent with Torgerson for intensive continua but not for extensive ones.<sup><a name="cite_ref-14_3" href="#cite_note-14">[14]</a></sup><sup><a name="cite_ref-5_3" href="#cite_note-5">[5]</a></sup>

**Bounded versus unbounded.** A distinct consideration concerns whether a continuum has a perceptual ceiling. **Lightness** (apparent surface reflectance) is bounded: it runs from black to white, and white is a genuine maximum—indeed the CIE defines lightness relative to a stimulus perceived as white, and Bonato and Gilchrist located a "luminosity threshold" (about 1.7× the luminance of white) that behaves like a maximum lightness value, beyond which a surface looks self-luminous.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup> **Brightness** (apparent luminance) has no such intrinsic upper bound. Arend and Spehar further showed that lightness, brightness and brightness contrast yield quantitatively different matches from the same displays, so they are not interchangeable.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup> A doubly bounded continuum supplies two natural anchors, which can make "fraction-of-the-range" judgments well defined in a way that an unbounded continuum does not—Plateau's black-to-white bisection being such a bounded case. A methodological consequence is that many experiments labelled as testing "brightness" in fact use bounded grayscale patches, closer to lightness than to unbounded brightness. Whether bounded lightness and unbounded brightness genuinely dissociate with respect to ratio-versus-difference judgment does not appear to have been tested directly.

## Relation to numerical cognition

Findings from [numerical cognition](https://en.wikipedia.org/wiki/Numerical_cognition) (Wikipedia)—in particular work on the "mental number line"—bear on the conjecture, chiefly on its numeral half and on the methodology of testing it rather than on the operation question itself.

The proposed logarithmic compression of the mental number line is, in effect, an independent characterisation of the same numeral distortion that $W$ encodes: the numbers people emit are not a veridical map of magnitude. Models of numerical estimation assume a logarithmically scaled number line with Weber-type noise, which by itself produces departures of numerals from numbers,<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> so the widespread multiplicativity failures may partly reflect the number representation rather than the sensory comparison. The same indeterminacy was framed earlier by Krueger's attempt to reconcile Fechner's logarithmic and Stevens's power laws—a formal cousin of the ratio-versus-difference ambiguity.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> Separately, the literature supplies the rationale for the non-symbolic paradigm: it taps the pre-verbal [approximate number system](https://en.wikipedia.org/wiki/Approximate_number_system) (Wikipedia), which appears to support more than one operation early in development and across species—McCrink and Wynn reported ratio abstraction in six-month-old infants,<sup><a name="cite_ref-28" href="#cite_note-28">[28]</a></sup> and Dehaene's "Subtracting pigeons" posed the logarithmic-versus-linear (difference-versus-ratio) question directly for animals.<sup><a name="cite_ref-29" href="#cite_note-29">[29]</a></sup> A compressed number line, however, *explains why* the indeterminacy arises rather than resolving it, and much of this work concerns numerosity—a countable, extensive dimension that may not transfer to intensive continua such as brightness.

## Status

There is no consensus, and the answer appears to depend on the question asked.

* **Where the conjecture still looks strong:** in explicit, numerically mediated tasks on intensive continua, the bulk of twentieth-century evidence favours a single operation, commutativity is robust, ratio judgments are demonstrably difficult, and Masin's intensive/extensive split offers a principled reason that ratio judgments of intensive magnitudes may be difference judgments in disguise.
* **Where it looks false:** in implicit, non-symbolic learning tasks, observers acquire two or three distinct comparative operations; and under Luce's representational assumptions the conjecture is inconsistent with the well-attested non-identity of $W$.

The cautious modern reading is that Torgerson identified a real and deep *indeterminacy* in numerical scaling data, but that whether it reflects the perceptual system as a whole is contested; the perceptual machinery may compute several relations that explicit numerical report then collapses and distorts.

## See also

* [Psychophysics](https://en.wikipedia.org/wiki/Psychophysics) (Wikipedia)
* [Stevens's power law](https://en.wikipedia.org/wiki/Stevens%27s_power_law) (Wikipedia)
* [Theory of conjoint measurement](https://en.wikipedia.org/wiki/Theory_of_conjoint_measurement) (Wikipedia)
* [Lightness](https://en.wikipedia.org/wiki/Lightness) (Wikipedia)
* [[Wanting and Liking]]

## References

1. <a name="cite_note-1">^</a> <sup>*[a](#cite_ref-1_0)* *[b](#cite_ref-1_1)*</sup> Torgerson, W. S. (1961). Distances and ratios in psychological scaling. *Acta Psychologica*, 19, 201–205.
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2_0)* *[b](#cite_ref-2_1)* *[c](#cite_ref-2_2)* *[d](#cite_ref-2_3)* *[e](#cite_ref-2_4)*</sup> Narens, L. (2006). Symmetry, direct measurement, and Torgerson's conjecture. *Journal of Mathematical Psychology*, 50(3), 290–301. (Includes the 2-ary/4-ary distinction and the discussions of Plateau (1872) and Pfanzagl (1968).)
3. <a name="cite_note-3">^</a> <sup>*[a](#cite_ref-3_0)* *[b](#cite_ref-3_1)*</sup> Birnbaum, M. H., & Elmasian, R. (1977). Loudness "ratios" and "differences" involve the same psychophysical operation. *Perception & Psychophysics*, 22(4), 383–391.
4. <a name="cite_note-4">^</a> <sup>*[a](#cite_ref-4_0)* *[b](#cite_ref-4_1)*</sup> Mellers, B. A., Davis, D. M., & Birnbaum, M. H. (1984). Weight of evidence supports one operation for "ratios" and "differences" of heaviness. *Journal of Experimental Psychology: Human Perception and Performance*, 10(2), 216–230.
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5_0)* *[b](#cite_ref-5_1)* *[c](#cite_ref-5_2)* *[d](#cite_ref-5_3)*</sup> Morton, N. J., Grice, M., Kemp, S., & Grace, R. C. (2024). Non-symbolic estimation of big and small ratios with accurate and noisy feedback. *Attention, Perception, & Psychophysics*, 86(6), 2169–2186. https://doi.org/10.3758/s13414-024-02914-6 . The Introduction reviews the modality literature (Birnbaum & Veit 1974; Veit 1978; Schneider et al. 1976; Birnbaum & Mellers 1978; Elmasian & Birnbaum 1984; de Graaf & Frijters 1988) and the predominance of difference operations.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Narens, L. (1996). A theory of ratio magnitude estimation. *Journal of Mathematical Psychology*, 40(2), 109–129.
7. <a name="cite_note-7">^</a> <sup>*[a](#cite_ref-7_0)* *[b](#cite_ref-7_1)*</sup> Luce, R. D. (2002). A psychophysical theory of intensity proportions, joint presentations, and matches. *Psychological Review*, 109(3), 520–532; and Luce, R. D. (2004). Symmetric and asymmetric matching of joint presentations. *Psychological Review*, 111(2), 446–454.
8. <a name="cite_note-8">^</a> <sup>*[a](#cite_ref-8_0)* *[b](#cite_ref-8_1)* *[c](#cite_ref-8_2)*</sup> Ellermeier, W., & Faulhammer, G. (2000). Empirical evaluation of axioms fundamental to Stevens's ratio-scaling approach: I. Loudness production. *Perception & Psychophysics*, 62(8), 1505–1511. https://doi.org/10.3758/BF03212151
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Zimmer, K. (2005). Examining the validity of numerical ratios in loudness fractionation. *Perception & Psychophysics*, 67(4), 569–579.
10. <a name="cite_note-10">^</a> <sup>*[a](#cite_ref-10_0)*</sup> Steingrimsson, R., & Luce, R. D. (2005, 2007). Empirical evaluation of a model of global psychophysical judgments (series I–IV). *Journal of Mathematical Psychology* (e.g. vols. 49 and 51), including the form of the weighting function $W$.
11. <a name="cite_note-11" href="#cite_ref-11">^</a> Augustin, T., & Maier, K. (2008). Empirical evaluation of the axioms of multiplicativity, commutativity, and monotonicity in ratio production of area. *Acta Psychologica*, 129(1), 208–216.
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Kattner, F., & Ellermeier, W. (2014). Fractionation of pitch intervals: An axiomatic study testing monotonicity, commutativity, and multiplicativity in musicians and non-musicians. *Attention, Perception, & Psychophysics*, 76(8), 2243–2256. https://doi.org/10.3758/s13414-014-0674-7
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Birkenbusch, J., et al. (2015). "Octuplicate this interval!" Axiomatic examination of the ratio properties of duration perception. *Attention, Perception, & Psychophysics*. https://doi.org/10.3758/s13414-015-0846-0
14. <a name="cite_note-14">^</a> <sup>*[a](#cite_ref-14_0)* *[b](#cite_ref-14_1)* *[c](#cite_ref-14_2)* *[d](#cite_ref-14_3)*</sup> Masin, S. C. (2013). On the ability to directly evaluate sensory ratios. *Attention, Perception, & Psychophysics*, 75(1), 194–204. https://doi.org/10.3758/s13414-012-0382-0 . See also Masin et al. (2019) on the extensive/intensive distinction (exact citation not independently verified here).
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Ellermeier, W., Kattner, F., & Raum, A. (2021). Cross-modal commutativity of magnitude productions of loudness and brightness. *Attention, Perception, & Psychophysics*. https://doi.org/10.3758/s13414-021-02324-y
16. <a name="cite_note-16">^</a> <sup>*[a](#cite_ref-16_0)* *[b](#cite_ref-16_1)* *[c](#cite_ref-16_2)* *[d](#cite_ref-16_3)* *[e](#cite_ref-16_4)*</sup> Grace, R. C., Morton, N. J., Ward, M. D., Wilson, A. J., & Kemp, S. (2018). Ratios and differences in perceptual comparison: A reexamination of Torgerson's conjecture. *Journal of Mathematical Psychology*, 87, 26–46 (volume/pages not independently verified). ScienceDirect identifier S0022249618300579.
17. <a name="cite_note-17">^</a> <sup>*[a](#cite_ref-17_0)*</sup> Luce, R. D. (2012), arguing that Torgerson's conjecture is probably false because, combined with the magnitude-production representation, it forces the distortion function $W$ to be the identity (exact venue/pagination not independently verified here); discussed in the secondary note "Torgerson's conjecture and Luce's magnitude production representation imply an empirically false property" (2012/2014).
18. <a name="cite_note-18" href="#cite_ref-18">^</a> Grace, R. C., and colleagues (2020). Differences and ratios in a nonsymbolic "artificial algebra": Effects of extended training. *Behavioural Processes* (exact author list and volume not independently verified). ScienceDirect identifier S0376635720304356.
19. <a name="cite_note-19">^</a> <sup>*[a](#cite_ref-19_0)* *[b](#cite_ref-19_1)*</sup> Mertens, A., Mertens, U. K., & Lerche, V. (2021). On the difficulty to think in ratios: a methodological bias in Stevens' magnitude estimation procedure. *Attention, Perception, & Psychophysics*, 83(5), 2347–2365. https://doi.org/10.3758/s13414-021-02266-5
20. <a name="cite_note-20" href="#cite_ref-20">^</a> Attneave, F. (1962). Perception and related areas. In S. Koch (Ed.), *Psychology: A Study of a Science* (Vol. 4). New York: McGraw-Hill; and Shepard, R. N. (1981). Psychological relations and psychophysical scales: On the status of "direct" psychophysical measurement. *Journal of Mathematical Psychology*, 24(1), 21–57.
21. <a name="cite_note-21" href="#cite_ref-21">^</a> Stevens, S. S. (1946). On the theory of scales of measurement. *Science*, 103(2684), 677–680. (A ratio scale has a fixed zero but an arbitrary unit.)
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Gärdenfors, P. (2000). *Conceptual Spaces: The Geometry of Thought*. Cambridge, MA: MIT Press.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Maier, A., & Tsuchiya, N. (2025). Linking the structure of neuronal mechanisms to the structure of qualia. *Philosophy and the Mind Sciences*, 6. See also Zaidi, Q., et al. (2013). Perceptual spaces: Mathematical structures to neural mechanisms. *Journal of Neuroscience*, 33(45), 17597–17602.
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Bonato, F., & Gilchrist, A. L. (1999). The perception of luminosity on different backgrounds and in different illuminations. *Perception & Psychophysics*, 61(5), 786–797. The CIE definition of lightness as relative to a "white" stimulus is standard in colour science.
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Arend, L. E., & Spehar, B. (1993). Lightness, brightness, and brightness contrast: 1. Illuminance variation; 2. Reflectance variation. *Perception & Psychophysics*, 54(4), 446–456 and 457–468.
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Izard, V., & Dehaene, S. (2008). Calibrating the mental number line. *Cognition*, 106(3), 1221–1247. https://doi.org/10.1016/j.cognition.2007.06.004
27. <a name="cite_note-27" href="#cite_ref-27">^</a> Krueger, L. E. (1989). Reconciling Fechner and Stevens: Toward a unified psychological law. *Behavioral and Brain Sciences*, 12(2), 251–276.
28. <a name="cite_note-28" href="#cite_ref-28">^</a> McCrink, K., & Wynn, K. (2007). Ratio abstraction by 6-month-old infants. *Psychological Science*, 18(8), 740–745.
29. <a name="cite_note-29" href="#cite_ref-29">^</a> Dehaene, S. (2001). Subtracting pigeons: Logarithmic or linear? *Psychological Science*, 12(3), 244–246.
