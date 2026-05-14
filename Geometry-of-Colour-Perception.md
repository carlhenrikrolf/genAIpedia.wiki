# Geometry of Colour Perception

The **geometry of colour perception** concerns the mathematical structures that describe how colours are perceived, mixed, and discriminated by the human visual system. Beginning with Grassmann's laws of additive colour mixture and Schrödinger's axiomatisation, the field has established that perceived colour space has the structure of a convex cone in a three-dimensional vector space. Subsequent work by Resnikoff and others has investigated the Riemannian metric on this space and its relationship to perceptual uniformity.

## Grassmann's laws and the convex cone

Hermann Grassmann established in 1853 that the additive mixture of coloured lights obeys three laws: any colour can be matched by a suitable mixture of three fixed primary lights; the match is continuous (small changes in the stimulus produce small changes in the match); and mixtures are additive and symmetric.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup>

These laws imply that the set of perceived colours has the structure of a **convex cone** in a three-dimensional vector space.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> A convex cone is a set $\mathcal{P}$ such that if $x, y \in \mathcal{P}$ and $\alpha, \beta > 0$, then $\alpha x + \beta y \in \mathcal{P}$. The three-dimensionality reflects the existence of three types of cone photoreceptor (L, M, S) in normal human vision, but the convex cone structure is a statement about perceptual equivalence classes (metamers), not directly about receptor physiology.

The **spectral locus** — the set of chromaticities corresponding to monochromatic (single-wavelength) lights — forms a curve on the boundary of this cone. Every visible colour lies in the convex hull of the spectral locus together with the "line of purples" connecting its two endpoints.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup>

## Schrödinger's axioms

Erwin Schrödinger formalised the properties of colour perception as a set of axioms on the perceived colour space $\mathcal{P}$:<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup>

1. **Linearity.** If lights $a$ and $b$ are metameric (perceptually identical), and $c$ and $d$ are metameric, then $a + c$ and $b + d$ are metameric.
2. **Proportionality.** If $a$ and $b$ are metameric, then $\alpha a$ and $\alpha b$ are metameric for any $\alpha > 0$.
3. **Convexity.** The line segment joining any two perceived colours consists entirely of perceived colours.

Together these axioms imply that $\mathcal{P}$ is a regular convex cone.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup> Axiom 3 is equivalent to closure under conical convex combinations: linear combinations with positive coefficients summing to 1.

## Chromaticity and the simplex

By normalising out the luminance component $Y$, the three-dimensional colour cone can be projected onto a two-dimensional **chromaticity diagram**. In the CIE 1931 system, the chromaticity coordinates are defined as $x = X/(X+Y+Z)$, $y = Y/(X+Y+Z)$, where $X$, $Y$, $Z$ are the tristimulus values.<sup><a name="cite_ref-3_1" href="#cite_note-3">[3]</a></sup> Since $x + y + z = 1$, the chromaticity coordinates lie on a 2-simplex in $(x, y, z)$-space, and the visible gamut is a convex region within this simplex.

However, the visible gamut is not itself a simplex. A simplex has finitely many extreme points (vertices) and flat faces. The colour gamut has **infinitely many extreme points** — every point on the spectral locus is an extreme point, since a monochromatic light cannot be produced by mixing other lights. The boundary of the gamut follows the smooth spectral locus curve, not the flat edges of a polygon.<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup>

When three real primaries (such as the R, G, B phosphors of a display) are chosen, the set of colours they can produce forms a triangle inscribed within the gamut. No choice of three real primaries can span the entire gamut, because the gamut boundary is curved. The CIE XYZ primaries are defined as "imaginary" primaries lying outside the gamut precisely to ensure that all visible colours receive non-negative coordinates.<sup><a name="cite_ref-3_2" href="#cite_note-3">[3]</a></sup>

## Resnikoff's classification

H.L. Resnikoff showed in 1974 that, under Schrödinger's axioms supplemented with a **homogeneity hypothesis** (that background adaptation acts transitively on perceived colour space), there are only two possible geometric structures for $\mathcal{P}$:<sup><a name="cite_ref-5_2" href="#cite_note-5">[5]</a></sup>

1. $\mathcal{P} \cong \mathbb{R}_{>0}^3$, the positive octant with componentwise multiplication (corresponding to independent channels).
2. $\mathcal{P} \cong \mathrm{Pos}(3)$, the cone of $3 \times 3$ positive-definite symmetric matrices (corresponding to channels with interactions).

In each case, Resnikoff derived a unique (up to constants) Riemannian metric invariant under the group of background transformations. The first case yields a metric in which the three channels contribute independently; the second yields a richer geometry with cross-channel terms. Subsequent work has shown that the Riemannian metrics singled out by Resnikoff are not fully compatible with certain psychophysical phenomena such as the crispening effect, motivating further research on perceptual colour metrics.<sup><a name="cite_ref-5_3" href="#cite_note-5">[5]</a></sup>

## Opponent-process structure and phenomenal bases

The convex cone model describes colour from the perspective of stimulus mixture. From a phenomenological perspective, colour appearance is often described using Hering's **opponent-process theory**, which posits two chromatic axes — red–green and blue–yellow — plus an achromatic lightness axis.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup>

The **unique hues** (unique red, green, blue, and yellow — each defined as the hue that appears to contain no trace of its neighbours) serve as phenomenological reference points. The Natural Color System (NCS), developed by Hård and Sivik, parametrises colour appearance by the perceived resemblance to these four unique hues plus white and black, giving six phenomenological basis qualities.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup>

This raises a question about the relationship between the three-dimensional stimulus space and the phenomenal quality space. The stimulus space is three-dimensional because of the three cone types, but the phenomenal space could have a different structure. Four chromatic unique hues, rather than three, serve as the phenomenal bases for hue appearance. The opponent-process axes suggest that chromatic experience may be organised as two signed (bipolar) dimensions with natural neutral points, rather than as convex combinations in a simplex.<sup><a name="cite_ref-6_1" href="#cite_note-6">[6]</a></sup>

## Perceptual uniformity and colour difference

A persistent challenge in colour science is that the Euclidean distance in CIE XYZ space does not correspond to perceived colour difference. MacAdam showed in 1942 that equal-difference contours in the chromaticity diagram are ellipses of varying size and orientation, not circles.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup> This means that the "natural" metric on perceived colour space is not Euclidean but a more complex Riemannian metric.

Successive CIE standards — CIELAB (1976), CIEDE94, and CIEDE2000 — have attempted to construct more perceptually uniform colour spaces through nonlinear transformations and correction terms.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> The CIELAB space uses a cube-root compression to approximate perceptual uniformity, and the CIEDE2000 formula adds weighting functions for lightness, chroma, and hue to improve agreement with perceptual data. None of these is derived from first principles; they are empirical corrections fitted to discrimination data.

## Relation to conceptual spaces

Peter Gärdenfors's **conceptual spaces** framework treats colour as a paradigm example of a perceptual quality domain.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> In this framework, colour is an **integral** domain: its constituent dimensions (hue, saturation, lightness) are not separable — one cannot perceive hue independently of lightness. The colour solid (sometimes called the colour spindle) is a convex body in which cross-sections at constant lightness are discs of varying radius, shrinking to a point at black and at maximum lightness.

Gärdenfors notes that different quality dimensions can have different topological structures: hue is circular, lightness and saturation are half-lines. This diversity of dimensional structures within a single perceptual domain highlights the difficulty of capturing colour geometry with a single algebraic framework.

## See also

- [Convex cone](https://en.wikipedia.org/wiki/Convex_cone) (Wikipedia)
- [CIE 1931 color space](https://en.wikipedia.org/wiki/CIE_1931_color_space) (Wikipedia)
- [Opponent process](https://en.wikipedia.org/wiki/Opponent_process) (Wikipedia)
- [Psychophysical Scaling](Psychophysical-Scaling.md)
- [Barycentric Algebra](Barycentric-Algebra.md)

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Grassmann, H. (1853). Zur Theorie der Farbenmischung. *Annalen der Physik*, 165(5), 69–84.
2. <a name="cite_note-2" href="#cite_ref-2">^</a> Schrödinger, E. (1920). Grundlinien einer Theorie der Farbenmetrik im Tagessehen. *Annalen der Physik*, 368(21), 397–456. (See also: Niall, K.K. (Ed.) (2017). *Erwin Schrödinger's Color Theory: Translated with Modern Commentary*. Springer.)
3. <a name="cite_note-3">^</a> <sup>*[a](#cite_ref-3)* *[b](#cite_ref-3_1)* *[c](#cite_ref-3_2)*</sup> Wyszecki, G. & Stiles, W.S. (1982). *Color Science: Concepts and Methods, Quantitative Data and Formulae* (2nd ed.). Wiley.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Schrödinger, E. (1920). Grundlinien einer Theorie der Farbenmetrik im Tagessehen. *Annalen der Physik*, 368(21), 397–456.
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5)* *[b](#cite_ref-5_1)* *[c](#cite_ref-5_2)* *[d](#cite_ref-5_3)*</sup> Provenzi, E. & Berthier, M. (2020). Geometry of Color Perception. Part 1: Structures and Metrics of a Homogeneous Color Space. *The Journal of Mathematical Neuroscience*, 10, 7.
6. <a name="cite_note-6">^</a> <sup>*[a](#cite_ref-6)* *[b](#cite_ref-6_1)*</sup> Hurvich, L.M. & Jameson, D. (1957). An Opponent-Process Theory of Color Vision. *Psychological Review*, 64(6), 384–404.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Hård, A. & Sivik, L. (1981). NCS — Natural Color System: A Swedish Standard for Color Notation. *Color Research and Application*, 6(3), 129–138.
8. <a name="cite_note-8" href="#cite_ref-8">^</a> MacAdam, D.L. (1942). Visual Sensitivities to Color Differences in Daylight. *Journal of the Optical Society of America*, 32(5), 247–274.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Sharma, G., Wu, W. & Dalal, E.N. (2005). The CIEDE2000 Color-Difference Formula: Implementation Notes, Supplementary Test Data, and Mathematical Observations. *Color Research and Application*, 30(1), 21–30.
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Gärdenfors, P. (2000). *Conceptual Spaces: The Geometry of Thought*. MIT Press.
