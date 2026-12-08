**Geometry of Vowel Perception** is the study of how the acoustic *formant* pattern of a vowel — chiefly the frequencies of the first two vocal-tract resonances, $F_1$ and $F_2$, relative to the fundamental $F_0$ — is mapped onto perceived vowel quality, and of the mathematical structure (dimensionality, metric, transformation group, category structure) of the resulting perceptual space. It is the *psychophysical* counterpart to the acoustic and articulatory "formant analysis" of speech (see *formant analysis* ([Wikipedia](https://en.wikipedia.org/wiki/Formant))), which relates resonance frequencies more directly to articulation and phonological features. Where the acoustic account asks *what frequencies* a vowel has, the psychophysical account asks *what space of experiences* those frequencies index, and whether that space is Euclidean, affine, vector-like, or something weaker.

The subject sits alongside the [[Geometry of Colour Perception]] as a second worked case of a low-dimensional [[Psychophysical Scaling|perceptual space]] built by dimensional reduction from a high-dimensional physical stimulus (a spectrum), and many of its open questions — Is the space a metric space? A vector space? How do categories carve it up? How much of its shape is universal versus culturally learned? — are shared with colour science.

## Acoustic substrate

Under the source–filter model of speech, the glottal source (periodic at $F_0$) is filtered by the vocal tract, whose resonances appear as spectral peaks called *formants*.<sup><a name="cite_ref-1_0" href="#cite_note-1">[1]</a></sup> The two lowest, $F_1$ and $F_2$, carry most of the information distinguishing vowel qualities: to a first approximation $F_1$ varies inversely with vowel *height* (tongue-jaw openness) and $F_2$ tracks *backness/frontness* and lip *rounding*.<sup><a name="cite_ref-1_1" href="#cite_note-1">[1]</a></sup> $F_0$ (heard as pitch) is largely separable from vowel identity, though the two interact at high pitch (see below). The conventional *vowel diagram* plots vowels on inverted $F_1$ (vertical) and $F_2$ (horizontal) axes, producing the familiar triangular/quadrilateral arrangement. This article treats vowels as the primary case; consonantal spectra (e.g. fricative place cued by spectral centre of gravity) and non-speech timbre spaces (e.g. musical-instrument timbre) are referenced where they illuminate the geometry.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup>

```mermaid
flowchart LR
    A["Glottal source (F0)"] --> B["Vocal-tract filter (resonances)"]
    B --> C["Acoustic spectrum: F1, F2, F3, ..."]
    C --> D["Auditory transform (Hz to Bark / ERB / mel)"]
    D --> E["Spectral integration: effective F2-prime within ~3.5 Bark"]
    E --> F["~2D perceptual vowel space"]
    F --> G["Categorical labelling (language-specific)"]
```

## From physical frequency to auditory axes

The perceptually relevant coordinates are not raw hertz but *auditorily warped* frequencies. Standard transforms include the **Bark** scale (critical-band rate; Zwicker),<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> the **ERB-rate** scale (Glasberg & Moore),<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> and the **mel** scale of pitch. These are roughly logarithmic above ~500 Hz and more linear below, compressing high frequencies to reflect cochlear filtering. Analytic Hz→Bark expressions were given by Traunmüller.<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup>

A recurring finding is that vowel-relevant contrasts are better expressed as *differences* between auditory-scaled formants than as absolute values: Syrdal & Gopal modelled American English vowels using Bark differences such as $F_1{-}F_0$ (correlating with height/openness) and $F_3{-}F_2$ (with frontness),<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> and Traunmüller found the openness percept tied to the $F_1{-}F_0$ Bark distance.<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup> Working in a difference space is significant for the algebra of the space: it means the perceptually meaningful quantities are *relations* between spectral landmarks, not the landmarks themselves — an early hint that the natural structure is relational (metric/affine) rather than a fixed coordinate vector.

## Is the perceptual space Euclidean?

Multidimensional scaling (MDS) of vowel dissimilarity judgements repeatedly recovers a **two-dimensional** perceptual space, even when many acoustic parameters are varied. In a set of MDS experiments on subphonemic vowel differences, the physical $F_1 \times F_2$ stimulus space always mapped to a 2-D perceptual configuration, and the best-fitting metric was the **Euclidean distance between $F_1$ and $F_2$ in Bark**.<sup><a name="cite_ref-7_0" href="#cite_note-7">[7]</a></sup> Writing $z(\cdot)$ for the Bark-transformed frequency, the local perceptual distance between vowels $v_1,v_2$ is approximately

```math
d(v_1,v_2)\;\approx\;\sqrt{\big(z(F_1^{(1)})-z(F_1^{(2)})\big)^2+\big(z(F_2'^{(1)})-z(F_2'^{(2)})\big)^2},
```

where $F_2'$ is the *effective second formant* discussed below. Rosner & Pickering's monograph synthesises this line of work into a computational auditory theory of vowel identification and constancy.<sup><a name="cite_ref-8_0" href="#cite_note-8">[8]</a></sup>

Two qualifications keep this from settling the "is it Euclidean" question:

- **Points confirming local Euclidean structure.** Independent MDS studies — including neural analogues using the auditory Acoustic Change Complex in infants — fit two-dimensional (near-)Euclidean maps to vowel data with high variance explained,<sup><a name="cite_ref-9_0" href="#cite_note-9">[9]</a></sup> and cross-species MDS recovers $F_1$/$`F_2`$-aligned dimensions in both humans and monkeys.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> Within a small neighbourhood, the Bark-Euclidean model is a good approximation.
- **Points complicating global Euclidean structure.** The space is *warped*, not homogeneous: distances shrink near category prototypes (the perceptual magnet effect, below), so a single global Euclidean metric over-predicts discriminability near category centres. Moreover, MDS distances inherit only the scale type its assumptions license; whether recovered inter-point distances carry ratio- or merely interval-scale meaning is exactly the sort of question raised by [[Torgerson's Conjecture]] and [[Ordered Algebraic Structures in Measurement Theory|measurement theory]] more generally. The honest summary is *locally low-dimensional and approximately Euclidean in Bark coordinates, globally non-uniform.*

## Dimensionality and the effective second formant

Real vowels have more than two formants, yet the perceptual space is ~2-D. The bridge is **spectral integration**: when two formants lie within a critical distance of roughly **3.5 Bark**, the auditory system merges them into a single perceived peak at their intensity-weighted **centre of gravity** (COG), a phenomenon demonstrated by Chistovich and Lublinskaya.<sup><a name="cite_ref-11_0" href="#cite_note-11">[11]</a></sup> Higher formants ($F_2, F_3, F_4$) that fall within this window collapse into one **effective second formant $F_2'$**, so that a multi-formant front vowel is matched by a two-formant stimulus of appropriate $F_2'$.<sup><a name="cite_ref-12_0" href="#cite_note-12">[12]</a></sup> This is what allows a genuinely $\geq 4$-formant stimulus to be located in a 2-D $F_1$–$`F_2'`$ plane.

The COG/$`F_2'`$ account is contested, giving the usual two sides:

- **Supporting.** Two-formant substitution works when formant separation is below ~3.5 Bark; amplitude manipulations shift perceived quality as a COG mechanism predicts; and $F_2'$ improves two-dimensional models of front-vowel perception (Bladon & Fant; Carlson, Fant & Granström).<sup><a name="cite_ref-12_1" href="#cite_note-12">[12]</a></sup>
- **Against.** Some matching experiments find formant-amplitude effects that a simple averaging mechanism cannot explain, and $F_2'$ formulae can be ambiguous (one $F_2'$ mapping to several vowel qualities), motivating **whole-spectrum** rather than pure-formant models of vowel identity.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> On these views the "2-D" space is an emergent low-rank summary of a higher-dimensional spectral-shape representation, not a literal two-parameter code.

## Is it a vector space? Origin, addition, and normalization

A natural temptation is to treat a vowel as a vector $`(F_1,F_2)\in\mathbb{R}_{>0}^2`$ and the space as a real vector space with the usual scalar field. On inspection this is the wrong algebra, for reasons that also answer *"is it a vector space with a certain scalar field?"* negatively in the strict sense:

- **No natural origin.** No vowel plays the role of $\mathbf{0}$; "the absence of a vowel" is silence, not a point in quality space. Without a distinguished origin the object is at most an *affine* space, where differences of points are meaningful but points themselves are not privileged.
- **No meaningful addition or scalar multiplication.** There is no perceptual operation that returns "$`/i/ + /u/`$" or "$`2\times/a/`$." What *is* well defined is *dissimilarity* and *betweenness* (a vowel perceptually between two others), which are metric/ordered notions, not linear-algebraic ones.
- **The relevant invariances are affine and log-affine.** Speaker normalization — removing the fact that a child's and a bass's $/i/$ differ in absolute hertz — is implemented by transformations of the formant plane. Lobanov's method $z$-scores each formant within a speaker (an affine map);<sup><a name="cite_ref-14_0" href="#cite_note-14">[14]</a></sup> Nearey's log-mean method subtracts a speaker's mean log-formant (a translation in log-frequency).<sup><a name="cite_ref-15_0" href="#cite_note-15">[15]</a></sup> Crucially, Nearey showed that **only a restricted subset of affine transformations preserves phonetic identity**: independent multiplicative scaling of the $F_1$ and $F_2$ axes, or rotations of the plane, *change* perceived vowel quality.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> A bare vector/affine space would be indifferent to rotation and axis rescaling; vowel space is not. That privileged orientation and metric is extra structure on top of the affine skeleton.

So the best-supported description is a **(locally) metric space with an approximately Euclidean Bark metric and a non-arbitrary set of axes**, equipped with a **restricted normalization group** rather than the full affine group — closer to a bounded, oriented metric manifold than to a vector space over a scalar field. This is stated as a caution, not a theorem: no located source formalises vowel space as a vector space with a specified scalar field, and where such a description is used informally it should be read as loose shorthand for "a 2-D coordinate chart," not a claim about linear structure. A residual debate concerns whether normalization scale-factors are even *psychologically real*, or merely convenient statistics; Nearey and others question their cognitive plausibility, since a listener would need the whole talker's vowel system to place one vowel.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup>

## Categorical structure: prototypes, boundaries, and reference vertices

Superimposed on the continuous metric is a **categorical** organisation. Phoneticians anchor the space with **cardinal vowels** (Daniel Jones): a set of peripheral *reference* vowels — the corner qualities $[i]$, $[a]$, $[\textscript{ɑ}]$, $[u]$ — that bound the region within which vowels can be produced and rarely occur themselves in any language.<sup><a name="cite_ref-18_0" href="#cite_note-18">[18]</a></sup> The "point vowels" $/i\ a\ u/$ are also **quantal** in Stevens's sense: articulatory configurations where formants merge and the acoustic output is *stable* against articulatory variation, making them acoustically robust anchors.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> Related **focal** vowels are defined by adjacent-formant merging.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> High-pitch MDS work finds vowels collapsing toward exactly these $/i\ a\ u/$ anchors as $F_0$ approaches ~1 kHz, consistent with their special status.<sup><a name="cite_ref-9_1" href="#cite_note-9">[9]</a></sup>

Two theories connect these vertices to whole inventories. **Dispersion theory** (Liljencrants & Lindblom) predicts attested vowel systems by placing vowels so as to maximise perceptual spread within the space,<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup> later refined as **Dispersion–Focalization Theory** adding a pull toward focal qualities.<sup><a name="cite_ref-20b" href="#cite_note-20">[20]</a></sup> Both treat the corner/point vowels as extremal reference points and other vowels as interior compromises — a structure worth keeping distinct from the metric claims above.

```mermaid
quadrantChart
    title Schematic vowel diagram (inverted F1 vertical, F2 horizontal)
    x-axis "F2 high (front)" --> "F2 low (back)"
    y-axis "F1 high (open)" --> "F1 low (close)"
    quadrant-1 "back close"
    quadrant-2 "front close"
    quadrant-3 "front open"
    quadrant-4 "back open"
    "i": [0.08, 0.95]
    "e": [0.18, 0.72]
    "a": [0.45, 0.06]
    "o": [0.80, 0.55]
    "u": [0.92, 0.93]
    "schwa": [0.50, 0.50]
```

## Cultural and native-language warping

How the continuous space is partitioned, and where distances are compressed, is partly *learned from the ambient language*. Kuhl's **perceptual magnet effect** describes shrunken perceptual distance near native-category prototypes: stimuli near a prototypical $/i/$ are harder to discriminate than equally spaced stimuli near a non-prototype.<sup><a name="cite_ref-22_0" href="#cite_note-22">[22]</a></sup> In the **Native Language Magnet** framework, prototypes act as attractors that warp the metric; English- and Swedish-learning infants show opposite warping around English $/i/$ versus Swedish $/y/$ by six months, tying the distortion to linguistic experience rather than raw acoustics.<sup><a name="cite_ref-23_0" href="#cite_note-23">[23]</a></sup><sup><a name="cite_ref-24_0" href="#cite_note-24">[24]</a></sup> Different languages therefore produce different **clusters** and different numbers of categories in the same physical $F_1$–$`F_2`$ plane.

Both sides of this are live:

- **Supporting.** Prototype goodness ratings predict generalisation; MDS reveals acoustic-space warping around prototypes; the effect appears in infants but not monkeys, implicating language experience.<sup><a name="cite_ref-24_1" href="#cite_note-24">[24]</a></sup>
- **Complicating.** Some studies fail to find the discrimination asymmetry (e.g. a null result across Australian English vowels), and *rational* reinterpretations model the "magnet" as ordinary optimal statistical inference given learned category variances rather than a special warping mechanism — which predicts boundary effects without positing literal prototype magnets.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup><sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup>

Isolating universal from language-specific structure is thus a central methodological problem, exactly paralleling the debate over universal versus learned colour categories.

## Analogy with colour space

The vowel diagram mixes overtone patterns into perceived timbres much as colour spindles, wheels, and chromaticity diagrams mix light wavelengths into perceived colours. The analogy is longstanding and generative, but it has sharp limits.

| Aspect | Vowel space | Colour space |
|---|---|---|
| Physical input | Continuous spectral envelope (formants) | Continuous spectral power distribution |
| Front-end sensors | Cochlear filter bank (many overlapping bands) | Three cone types (trichromacy) |
| Perceptual dimensionality | ~2 (F1, F2′), sometimes +F3 | 3 (two opponent axes + luminance) |
| Category structure | Vowel phonemes as convex-ish regions | Colour terms as convex-ish regions |
| Reference / extremes | Cardinal & point vowels /i a u/ | Primaries / unique hues |
| "Mixing" model | Vowel triangle/quadrilateral; formant interpolation | Maxwell colour triangle / chromaticity simplex (barycentric) |
| Cultural variation | Vowel inventories differ by language | Colour-term inventories differ by language |
| Local metric | Approx. Euclidean in Bark | Approx. Riemannian (locally) |
| Known global failure | Prototype warping; non-uniform | **Non-Riemannian** diminishing returns |

**Shared structure.** Both are cases of many spectral degrees of freedom compressed to a low-dimensional perceptual quality space in which natural categories occupy convex regions — the general thesis of Gärdenfors's *conceptual spaces*, which uses both colour and phonetic categories as illustrations.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> Both have *reference/extreme* qualities (colour primaries or unique hues; cardinal or point vowels), and in both, mixtures are often depicted **barycentrically**: colour by Maxwell's triangle / the CIE chromaticity diagram, whose interior points are convex combinations of primaries,<sup><a name="cite_ref-28" href="#cite_note-28">[28]</a></sup> and vowels by the interior of the vowel triangle/quadrilateral (see [[Barycentric Algebra]]). Both show categorical perception and language-shaped boundary placement. A designed sound space has even been built to make this explicit — the cylindrical Vowel–Type–Pitch space is presented as an auditory analogue of hue/saturation/lightness colour space, noting that vowel timbre is *locally continuous but globally categorical* and *culture-dependent*.<sup><a name="cite_ref-29" href="#cite_note-29">[29]</a></sup>

**Where the analogy breaks.**

- **Sensor architecture and dimensionality.** Colour's three dimensions descend from exactly three cone classes; vowels' ~two dimensions emerge from a continuous filter bank with no fixed number of "primary" channels. There is no vowel analogue of trichromacy fixing the dimension count.
- **Physical status of "mixing".** Additive/subtractive colour mixture is a *physical* operation on light that yields a stimulus perceived as intermediate. Interpolating $F_1$/$`F_2`$ between two vowels is a manipulation of a *parameterisation*, not a superposition of the two vowel spectra; superposing two vowel signals does not generally produce the perceptually intermediate vowel. The barycentric picture is thus more literal for colour than for vowels.
- **Global geometry.** Colour space has a proven **non-Riemannian** anomaly: large differences are perceived as *less* than the sum of small steps (diminishing returns), which no Riemannian metric can capture (Bujack et al.).<sup><a name="cite_ref-30" href="#cite_note-30">[30]</a></sup> Whether an analogous additivity failure holds for vowel-quality distances has not, as far as located sources show, been established; it is an open empirical question, and a natural one to pose given the prototype-warping already documented.
- **Time.** Vowels are inherently temporal (diphthongs are trajectories, and the vowel percept interacts with $F_0$ and duration); static colour patches are not. The vowel space is arguably better thought of as a space of *paths* than of points.

## The vertex-and-intermediate picture: nearest literature

A tempting simplification treats perceived timbres as **vertices of a simplex**, with intermediate qualities obtained by moving between vertices, and with the number of vertices and their mapping to physical inputs varying by culture — mirroring a barycentric colour triangle. Several strands of published work *resemble* this picture without asserting it in that exact form:

- **Corner/cardinal vowels as polygon vertices.** Clinical and sociophonetic work routinely computes a speaker's *vowel space area* as the area of the polygon whose vertices are the corner vowels, treating $/i\ a\ u/$ (etc.) as literal vertices of a convex region.<sup><a name="cite_ref-18_1" href="#cite_note-18">[18]</a></sup>
- **Dispersion/focalization** places interior vowels as compromises among extremal anchors.<sup><a name="cite_ref-21b" href="#cite_note-21">[21]</a></sup>
- **Chromaticity simplex** gives the colour analogue directly: primaries at the vertices, mixtures inside.<sup><a name="cite_ref-28b" href="#cite_note-28">[28]</a></sup>
- **Conceptual spaces** supply the general "convex region with prototype centre" formalism for both domains.<sup><a name="cite_ref-27b" href="#cite_note-27">[27]</a></sup>
- **Timbre spaces generally.** MDS of musical-instrument timbres yields low-dimensional spaces with interpretable axes, showing the same reduce-to-a-few-dimensions logic outside speech.<sup><a name="cite_ref-2b" href="#cite_note-2">[2]</a></sup>

These are convergent hints rather than a single model. No located source formalises vowel or timbre perception as a *simplex with barycentric interior and a culturally variable vertex count*; the closest formal commitments are the convex-region claim (Gärdenfors) and the vowel-polygon/dispersion constructions, which fix vertices at extremes rather than deriving intermediate qualities as explicit convex combinations. The gap between "categories are convex regions" and "qualities are barycentric mixtures of a discrete vertex set" is precisely where such a model would have to do new work, and is flagged here as unfilled in the sources consulted rather than as an established result.

## See also

- [[Geometry of Colour Perception]]
- [[Psychophysical Scaling]]
- [[Cross Modality Matching]]
- [[Barycentric Algebra]]
- [[Ordered Algebraic Structures in Measurement Theory]]
- [[Torgerson's Conjecture]]
- [[Algebraic Psychophysics]]

## References

1. <a name="cite_note-1">^</a> <sup>*[a](#cite_ref-1_0)* *[b](#cite_ref-1_1)*</sup> Fant, G. (1960). *Acoustic Theory of Speech Production*. The Hague: Mouton. See also Rosner & Pickering (1994), note 8, for a review of $F_1$/$`F_2`$–articulation relations. (Standard source; specific edition not re-verified here.)
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2)* *[b](#cite_ref-2b)*</sup> Grey, J. M. (1977). Multidimensional perceptual scaling of musical timbres. *Journal of the Acoustical Society of America*, 61(5), 1270–1277.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Zwicker, E. (1961). Subdivision of the audible frequency range into critical bands (Frequenzgruppen). *Journal of the Acoustical Society of America*, 33(2), 248.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Glasberg, B. R., & Moore, B. C. J. (1990). Derivation of auditory filter shapes from notched-noise data. *Hearing Research*, 47(1–2), 103–138.
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5_0)* *[b](#cite_ref-5_1)*</sup> Traunmüller, H. (1990). Analytical expressions for the tonotopic sensory scale. *Journal of the Acoustical Society of America*, 88(1), 97–100. See also Traunmüller, H. (1981). Perceptual dimension of openness in vowels. *Journal of the Acoustical Society of America*, 69(5), 1465–1475.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Syrdal, A. K., & Gopal, H. S. (1986). A perceptual model of vowel recognition based on the auditory representation of American English vowels. *Journal of the Acoustical Society of America*, 79(4), 1086–1100.
7. <a name="cite_note-7" href="#cite_ref-7_0">^</a> *Perceptual differences between vowels located in a limited phonetic space.* (1989). *Journal of the Acoustical Society of America*, 85(4), 1726–1740. doi:10.1121/1.397962. (Author names could not be verified from the record accessed — the PubMed page was CAPTCHA-blocked and the abstract sources consulted did not list authorship; the finding "best metric = Euclidean distance between $F_1$ and $F_2$ in barks" is quoted from the abstract and should be checked against the original before citation in formal work.)
8. <a name="cite_note-8" href="#cite_ref-8_0">^</a> Rosner, B. S., & Pickering, J. B. (1994). *Vowel Perception and Production*. Oxford: Oxford University Press.
9. <a name="cite_note-9">^</a> <sup>*[a](#cite_ref-9_0)* *[b](#cite_ref-9_1)*</sup> McCarthy, K. M., Skoruppa, K., & Iverson, P. (2019). Development of neural perceptual vowel spaces during the first year of life. *Scientific Reports*, 9, 19560. See also Friedrichs, D., Dellwo, V., et al. (2017). *Journal of the Acoustical Society of America*, 142, 1025–1033; and Friedrichs & Dellwo (2023), *Proc. ICPhS* (preprint arXiv:2309.06946 — **preprint**).
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Sinnott, J. M., & (collaborators) (1997). A multidimensional scaling analysis of vowel discrimination in humans and monkeys. *Perception & Psychophysics*, 59(8), 1214–1224. (First-author attribution inferred from the journal record; verify before formal citation.)
11. <a name="cite_note-11" href="#cite_ref-11_0">^</a> Chistovich, L. A., & Lublinskaya, V. V. (1979). The "center of gravity" effect in vowel spectra and critical distance between the formants. *Hearing Research*, 1(3), 185–195.
12. <a name="cite_note-12">^</a> <sup>*[a](#cite_ref-12_0)* *[b](#cite_ref-12_1)*</sup> Bladon, R. A. W., & Fant, G. (1978). A two-formant model and the cardinal vowels. *STL-QPSR* (KTH), 1/1978, 1–8; Bladon, A. (1983). Two-formant models of vowel perception: shortcomings and enhancement. *Speech Communication*, 2(4), 305–313; Carlson, R., Fant, G., & Granström, B. (1975). Two-formant models, pitch, and vowel perception. In *Auditory Analysis and Perception of Speech*.
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Ito, M., Tsuchida, J., & Yano, M. (2001). On the effectiveness of whole spectral shape for vowel perception. *Journal of the Acoustical Society of America*, 110(2), 1141–1149. See also the back-vowel centre-of-gravity study, *Journal of the Acoustical Society of America* (PubMed ID 1775650), which reports amplitude effects incompatible with simple formant-averaging.
14. <a name="cite_note-14" href="#cite_ref-14_0">^</a> Lobanov, B. M. (1971). Classification of Russian vowels spoken by different speakers. *Journal of the Acoustical Society of America*, 49(2B), 606–608.
15. <a name="cite_note-15" href="#cite_ref-15_0">^</a> Nearey, T. M. (1978). *Phonetic Feature Systems for Vowels*. Bloomington: Indiana University Linguistics Club. See also Adank, P., Smits, R., & van Hout, R. (2004). A comparison of vowel normalization procedures for language variation research. *Journal of the Acoustical Society of America*, 116(5), 3099–3107.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Nearey, T. M. (1983). Vowel-space normalization procedures and phone-preserving transformations of synthetic vowels. *Journal of the Acoustical Society of America*, 74(S1), S17. doi:10.1121/1.2020835.
17. <a name="cite_note-17" href="#cite_ref-17">^</a> Nearey, T. M. (1989). Static, dynamic, and relational properties in vowel perception. *Journal of the Acoustical Society of America*, 85(5), 2088–2113; discussed in Geng, C., & Mooshammer, C. (2009), *Journal of the Acoustical Society of America*, 125(5).
18. <a name="cite_note-18">^</a> <sup>*[a](#cite_ref-18_0)* *[b](#cite_ref-18_1)*</sup> Jones, D. (1972 [1918]). *An Outline of English Phonetics* (9th ed.). Cambridge: Heffer. Cardinal vowels are peripheral reference qualities defining the boundary of the vowel space; corner vowels are used as vertices in vowel-space-area measures in clinical phonetics.
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Stevens, K. N. (1989). On the quantal nature of speech. *Journal of Phonetics*, 17(1–2), 3–45.
20. <a name="cite_note-20">^</a> <sup>*[a](#cite_ref-20)* *[b](#cite_ref-20b)*</sup> Schwartz, J.-L., Boë, L.-J., Vallée, N., & Abry, C. (1997). The Dispersion–Focalization Theory of vowel systems. *Journal of Phonetics*, 25(3), 255–286; and Schwartz & Boë, on focal (formant-merging) reference vowels.
21. <a name="cite_note-21">^</a> <sup>*[a](#cite_ref-21)* *[b](#cite_ref-21b)*</sup> Liljencrants, J., & Lindblom, B. (1972). Numerical simulation of vowel quality systems: the role of perceptual contrast. *Language*, 48(4), 839–862.
22. <a name="cite_note-22" href="#cite_ref-22_0">^</a> Kuhl, P. K. (1991). Human adults and human infants show a "perceptual magnet effect" for the prototypes of speech categories: monkeys do not. *Perception & Psychophysics*, 50(2), 93–107.
23. <a name="cite_note-23" href="#cite_ref-23_0">^</a> Kuhl, P. K., Williams, K. A., Lacerda, F., Stevens, K. N., & Lindblom, B. (1992). Linguistic experience alters phonetic perception in infants by 6 months of age. *Science*, 255(5044), 606–608.
24. <a name="cite_note-24">^</a> <sup>*[a](#cite_ref-24_0)* *[b](#cite_ref-24_1)*</sup> Kuhl, P. K. (2000). A new view of language acquisition. *Proceedings of the National Academy of Sciences*, 97(22), 11850–11857. See also Iverson, P., & Kuhl, P. K. (1995). Mapping the perceptual magnet effect for speech using signal detection theory and multidimensional scaling. *Journal of the Acoustical Society of America*, 97(1), 553–562.
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Thyer, N., Hickson, L., & Dodd, B. — and, for a null result across Australian English vowels, the study reported in *Perception & Psychophysics* / *Memory & Cognition* finding no perceptual-magnet warping (see Springer record BF03212057). (Attributions partly inferred; verify before formal citation.)
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Feldman, N. H., Griffiths, T. L., & Morgan, J. L. (2009). The influence of categories on perception: explaining the perceptual magnet effect as optimal statistical inference. *Psychological Review*, 116(4), 752–782.
27. <a name="cite_note-27">^</a> <sup>*[a](#cite_ref-27)* *[b](#cite_ref-27b)*</sup> Gärdenfors, P. (2000). *Conceptual Spaces: The Geometry of Thought*. Cambridge, MA: MIT Press.
28. <a name="cite_note-28">^</a> <sup>*[a](#cite_ref-28)* *[b](#cite_ref-28b)*</sup> Wyszecki, G., & Stiles, W. S. (1982). *Color Science: Concepts and Methods, Quantitative Data and Formulae* (2nd ed.). New York: Wiley. On the barycentric structure of the chromaticity diagram and Maxwell's colour triangle.
29. <a name="cite_note-29" href="#cite_ref-29">^</a> *A perceptual sound space for auditory displays based on sung-vowel synthesis.* (2022). *Scientific Reports*, 12, 23736. https://www.nature.com/articles/s41598-022-23736-2 (author names not re-verified here).
30. <a name="cite_note-30" href="#cite_ref-30">^</a> Bujack, R., Teti, E., Miller, J., Caffrey, E., & Turton, T. L. (2022). The non-Riemannian nature of perceptual color space. *Proceedings of the National Academy of Sciences*, 119(18), e2119753119.
