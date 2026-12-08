**Mathematical models of time-consciousness** are formal descriptions of the temporal structure of conscious experience — in particular of the *specious present*, the short interval that is experienced as "now" and within which change, motion and persistence are directly perceived. Most such models take as their target the **retentionalist** account associated with Edmund Husserl, on which a momentary phase of experience contains, in addition to its present content, an implicit grasp of the just-past (*retention*) and the about-to-come (*protention*). The models surveyed here range from estimation-theoretic and dynamical accounts that are tied to psychophysics, through to topological and category-theoretic reconstructions of Husserl's own diagrams that remain largely descriptive. A recurring tension across the field is whether the felt continuity of the stream is a genuine feature of the underlying process or a constructed appearance, and whether models validated by a single phenomenologist's introspection can be tested against data from many observers.

## Background: the specious present and retentionalism

The notion of a temporally extended present was popularised by William James under the name *specious present* and has roots in E. R. Clay. Husserl's mature analysis, developed in lectures of 1904–1910, divides each phase of inner time-consciousness into three moments: a *primal impression* of the strict now, a *retention* of phases that have just elapsed, and a *protention* anticipating what is about to occur.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> Retention is held to be part of present perception rather than a recollection of it: a listener hears a melody as a melody, not as an isolated tone plus a memory of earlier tones.

Three families of position are usually distinguished in the philosophy of temporal experience (Temporal Consciousness, [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/consciousness-temporal/)):

- **Retentionalism** — experience of succession is achieved within a momentary act that represents a temporal interval (Husserl, Broad).
- **Extensionalism** — episodes of experiencing are themselves temporally extended and literally span the interval they present (e.g. Dainton, Phillips).
- **The cinematic view** — experience consists of a succession of strictly momentary, snapshot-like states that contain no genuine temporal spread.

Husserl illustrated the retentional structure with a now-canonical time-diagram in which a horizontal axis carries the flow of primal impressions and vertical axes carry the "comet's tail" of retentions accompanying each. The formal models below can be read as successive attempts to give that diagram a precise mathematical content.

## Husserl and the mathematization of phenomenology

Husserl is often read as hostile to mathematizing the mind. He attended Franz Brentano's lectures in the 1880s and turned from a career in mathematics to philosophy, and in the *Crisis* (1936) he criticised the Galilean "mathematization of nature" for substituting idealised formal objects for the lived world (*Lebenswelt*). This is sometimes taken to imply that phenomenology cannot be formalised.

Commentators have argued that the inference is too quick. Jeffrey Yoshimi notes that Husserl himself used diagrams and symbolic notation from the *Logical Investigations* onward and deployed concepts — manifolds, limits, sequences of states — that are recognisably those of what would later be called dynamical systems theory; on this reading Husserl objected to a *naïve* mathematization that replaces description, not to the disciplined use of formalism as an aid to description.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> The opposing view holds that Husserl's anti-naturalism rests on arguments that remain sound, so that contemporary attempts to mathematize phenomenology rest on a misunderstanding of the transcendental project.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> The disagreement frames the rest of the field: the estimation and dynamical models tend to treat phenomenological description as a source of constraints on a naturalistic theory, whereas the topological and category-theoretic models tend to treat formalism as an elucidation of the description itself.

## Formal characterisation of the retentional structure

A structural feature shared by several models is that the momentary content is represented together with its rate of change. If a present value $x$ (for instance the pitch or loudness of a tone) is paired with its first time-derivative $\dot{x}$, the pair $(x,\dot{x})$ is formally a tangent vector — an element of the tangent bundle $TM$ over the space $M$ of possible contents. The derivative component then plays the role of a minimal protention, the represented tendency of the content to continue changing.

This raises the question of higher-order structure. A representation that packages a value with its first $k$ derivatives,
```math
j^k_x = \bigl(x,\ \dot{x},\ \ddot{x},\ \dots,\ x^{(k)}\bigr),
```
is a **$k$-jet**: a single object that nonetheless encodes several orders of variation. The jet formalism gives a natural way to express the idea that change of higher order (acceleration, jerk) might be present in the underlying representation without being experienced as a separate quality — the orders are bundled into one apprehended item rather than appearing as distinct perceptual dimensions. The psychophysical evidence on whether observers perceive acceleration directly is discussed below.

Two further questions concern the operations involved. First, the comparison that yields the change component presupposes a way of taking the "difference" between two contents, and it is not settled whether this operation is subtractive, ratio-like, or something else; the underlying scale type of sensory continua is itself contested (see [Torgerson's conjecture](Torgerson's-Conjecture.md), [psychophysical scaling](Psychophysical-Scaling.md), and [ordered algebraic structures in measurement theory](Ordered-Algebraic-Structures-in-Measurement-Theory.md)). Second, the relation between successive phases — the "flow" by which a present phase becomes retained in a later one — is naturally modelled as a transition map or, in the dynamical-systems sense, a *flow* $\Phi_t$ acting on the state space. The trajectory-estimation and neurophenomenological models below supply two different mathematical realisations of that flow.

## Computational and dynamical models

### Trajectory estimation

Rick Grush's **trajectory estimation model** (TEM) holds that the perceptual system maintains not a momentary state estimate but an estimate of a short *trajectory*, implemented by an internal forward model of the Kalman-filter type.<sup><a name="cite_ref-4_0" href="#cite_note-4">[4]</a></sup> The estimator's state vector pairs a quantity with its rate of change — in target tracking, a position together with a velocity — which is precisely the tangent-vector structure described above; its time-update step is a concrete realisation of the flow $\Phi_t$, its prediction step corresponds to protention, and its smoothing over recent estimates to retention. A motivating virtue of the model is that it predicts temporal illusions: because the estimate is revised as new measurements arrive, the experienced position or order of recent events can be corrected after the fact, which connects directly to the postdictive phenomena discussed below.<sup><a name="cite_ref-4_1" href="#cite_note-4">[4]</a></sup> Grush later restricted the model's scope to sub-second ("B-series-like") structure, holding that longer-range temporal experience requires a different treatment.

An explicitly empirical instance of the same machinery is the Kalman-filter account of visual motion and position perception of Kwon, Tadin and Knill, in which past signals are weighted more heavily when current input is uncertain, reproducing human localisation data.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup>

### Hierarchical predictive processing

Wanja Wiese extended the trajectory-estimation model by embedding it in a hierarchical predictive-processing architecture.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> Protention is then not a single first-derivative term but top-down prediction operating at several temporal scales simultaneously, so that anticipations at coarse scales contextualise those at fine scales. The extension is a way to represent temporal structure at multiple grains rather than relying on a single rate-of-change term.

### Neurophenomenology

Francisco Varela's **neurophenomenology** of the specious present models the retention–impression–protention structure with the tools of nonlinear dynamics rather than estimation theory.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> The "now" is identified with a transient trajectory through the phase space of large-scale neural assemblies coupled as nonlinear oscillators, and the flow of the living present is a dynamical flow in the technical sense. Varela emphasised the *double intentionality* of retention — its simultaneous grasp of just-past content and of the streaming itself — which the simpler tangent-vector picture does not separate. Critics have questioned whether "retention as mechanism" is coherent and whether the mapping from dynamical structures to specific phenomenal contents has been made precise.

### Computational phenomenology and active inference

A more recent programme, sometimes called **computational phenomenology**, formalises Husserlian temporality in the language of Bayesian inference. Jeffrey Yoshimi's dynamical-systems reconstruction represents possible conscious states as points in a state space, maps the Husserlian horizon to a mapping from possible states into an activation space, and adds explicit "expectation" and "learning" rules together with a supervenience function linking ways of seeing to sets of expected appearances; he also develops *open* dynamical systems to accommodate external input, since classical closed systems cannot.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup> Building on this, Bogotá and Djebbara analyse the temporal structure of the active-inference framework and argue that a continuous Husserlian temporality can be reconciled with the sequential structure of Bayesian networks, with a Markov blanket of the present moment integrating past and future in an asynchronous fashion.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> A related effort maps the retention–impression–protention triad onto the generative models of active inference.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup>

## Topological and algebraic models

### Riemannian and spherical readings of Husserl's diagram

Jean Petitot's **morphodynamics** applies differential geometry and catastrophe theory to perceptual form, providing a mathematical idiom for the eidetic structures Husserl described.<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup> In the temporal case, Horacio Banega reconstructs Husserl's own time-diagram, arguing that it is best read not on a flat plane but on a spherical surface, and connects it to Husserl's characterisation of time as a "one-dimensional orthoid multiplicity," a notion with roots in Riemann's theory of manifolds.<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> These readings make explicit that Husserl was already operating with a notion of manifold, which mitigates the charge that importing geometric structure is anachronistic.

### The asymmetric bicone

A topological model proposes representing the living present as an **asymmetric bicone**, the asymmetry encoding the structural difference between retention and protention: the retained past is treated as closed and determinate, the protended future as open and indeterminate.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> The model is presented as a constraint that prevents conflating the experience of time with the time of the object, and as an advance over the two-dimensional diagram, whose static geometry can suggest a misleading analogy with objective ("cosmic") time. The asymmetry is a point of contrast with tangent-vector formulations, which by default treat the forward (derivative) and backward (retained) components symmetrically.

### Category-theoretic models

Category theory has been applied because it is inherently relational, defining objects by their morphisms. A "monoid-now" model gives the twofold present an algebraic structure and represents the retention and protention relations as morphisms, with the composition operation modelling the chaining of successive phases; the same framework is linked to non-Western analyses of time in Nishida and Dōgen.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup> Such models foreground composition rather than a difference operation on contents, and are abstract in the sense that they carry little direct empirical content (see [category theory for optimization invariants](category-theory-for-optimization-invariants.md)).

## Comparison of models

The models differ along several axes: the core mathematical object, what plays the role of the present-plus-rate-of-change pair, what plays the role of the inter-phase flow, whether retention and protention are treated asymmetrically, how continuity is handled, and how closely the model is tied to empirical data.

| Model | Core formalism | Present + rate-of-change | Inter-phase "flow" | Retention/protention asymmetry | Continuity | Empirical grounding |
|---|---|---|---|---|---|---|
| Trajectory estimation (Grush) | Kalman / estimation theory | filter state $(x,\dot{x})$ | time-update map | yes (smoothing vs prediction) | continuous estimate, discrete updates | strong (illusions) |
| Hierarchical PP (Wiese) | predictive processing | state at each level | prediction across hierarchy | yes, multi-scale | either | moderate |
| Neurophenomenology (Varela) | nonlinear dynamical systems | phase-space point | dynamical flow $\Phi_t$ | yes (double intentionality) | continuous dynamics | weak / programmatic |
| Computational phenomenology (Yoshimi; Bogotá–Djebbara) | (open) dynamical systems; active inference | point in state space; belief state | update rule / Markov blanket | via expectation–learning rules | continuous reconciled with sequential | indirect |
| Riemannian diagram (Banega) | Riemannian manifold (sphere) | point on manifold | path on surface | structural, descriptive | continuous (geometric) | none (exegetical) |
| Asymmetric bicone | topology | point near an apex | traversal of the cone | strong (closed vs open) | topological | none |
| Monoid-now | category theory | object / present-monoid | morphism composition | relational | abstract | none |

```mermaid
quadrantChart
    title Formal models of time-consciousness
    x-axis Descriptive --> Empirically grounded
    y-axis Algebraic or topological --> Dynamical or computational
    quadrant-1 Computational and grounded
    quadrant-2 Dynamical and conceptual
    quadrant-3 Algebraic and conceptual
    quadrant-4 Algebraic and measurable
    "Grush TEM": [0.85, 0.80]
    "Kwon et al": [0.95, 0.72]
    "Wiese": [0.60, 0.85]
    "Varela": [0.35, 0.95]
    "Bogota and Djebbara": [0.30, 0.70]
    "Yoshimi": [0.42, 0.78]
    "Banega": [0.15, 0.22]
    "Asymmetric bicone": [0.20, 0.15]
    "Monoid-now": [0.12, 0.35]
```

A salient pattern is the split between an empirically anchored estimation/dynamics cluster (Grush, Kwon et al., Wiese, Varela, the active-inference work) and a descriptive-formal cluster (Banega, the bicone, the monoid-now), the latter not having been tested on observers. A second pattern is that almost every model except the bare tangent-vector formulation builds in retention/protention asymmetry, treating the past as determinate and the future as a region or distribution.

## Psychophysical and psychological evidence

### Sensory memory and short-term memory for pitch

Empirical work distinguishes several short-term auditory systems, which bear on what "retention" might correspond to. **Echoic memory**, the term introduced by Ulric Neisser, denotes a passive, pre-attentive auditory sensory store holding relatively raw acoustic information for on the order of a few seconds.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup> ([Echoic memory](https://en.wikipedia.org/wiki/Echoic_memory), Wikipedia.) It is commonly contrasted with attentional, rehearsable working memory. Phenomenological retention, being passive and automatic and forming part of the percept, is frequently aligned with the sensory-store and automatic-comparison layer rather than with deliberate working memory, whereas Husserl's *recollection* aligns with working memory.

For pitch specifically, Diana Deutsch demonstrated a dedicated store for tonal pitch that is separable from verbal short-term memory and that is interfered with specifically by intervening *tones* rather than by verbal or visual material.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> Such pitch traces both decay over seconds and suffer tone-specific interference, and the two can dissociate: in congenital amusia, pitch memory declines faster over unfilled delays than in controls.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup> This dedicated, interference-prone pitch store is a candidate substrate for the retention of a recent note or tonic in a melody, and the amusia dissociation is an example of validation across groups rather than by single-observer introspection.

A neural index relevant to the inter-phase comparison is the **mismatch negativity** (MMN), an event-related potential elicited around 100–200 ms after a stimulus that violates a regularity; it is a pre-attentive marker that a memory trace of the recent standard exists and is being compared against current input.<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup> ([Mismatch negativity](https://en.wikipedia.org/wiki/Mismatch_negativity), Wikipedia.) The MMN provides a population-level, non-introspective handle on a "compare present to recently retained" operation.

### Temporal integration windows

A long line of work associated with Ernst Pöppel posits hierarchical temporal windows: a high-frequency fusion window of roughly 30–40 ms and a low-frequency window of about 2–3 s experienced as the "subjective present," within which successive states are bound and compared before the earlier fades.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> Mismatch-negativity data have been read as supporting a discrete reading on which the subjective present is assembled in sequential ~3 s steps.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> This evidence is contested: a critical review concluded that most relevant findings are not consistent with a privileged 3 s window and that windows of integration are better defined by information density than by any fixed duration.<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup> The status of a discrete underlying segmentation beneath a continuous-seeming stream therefore remains open.

### Postdiction and the constructed present

A family of illusions shows that what is consciously experienced at a moment can be determined by stimuli arriving shortly afterward, which bears directly on whether the felt flow of the recent past is veridical. Eagleman and Sejnowski argued that visual awareness is **postdictive**: in the flash-lag effect the percept attributed to the time of a flash depends on events in roughly the following 80 ms.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup> ([Flash-lag illusion](https://en.wikipedia.org/wiki/Flash_lag_illusion), Wikipedia.) In **colour phi**, two differently coloured dots flashed in succession are seen as one dot moving and changing colour at the midpoint, even though the second colour cannot be known until the second dot appears, implying the experienced trajectory is formed retrospectively.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup> The **cutaneous rabbit** is a tactile analogue and is well captured by Bayesian inference with a low-speed prior.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup> ([Cutaneous rabbit](http://www.scholarpedia.org/article/The_Cutaneous_Rabbit_Effect:_Phenomenology_and_saltation), Scholarpedia.)

The postdictive interpretation is not unchallenged: Patel, Ögmen, Bedell and Sampath argued that the flash-lag data are consistent with a differential-latency account and rejected postdiction for that case, while motion-extrapolation accounts offer a predictive alternative.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> The general moral that the felt present is constructed rather than a transparent readout survives across these competing mechanisms, since on every account the percept does not coincide with an instantaneous world-state.

### Perception of velocity and acceleration

Whether higher-order temporal derivatives are perceived directly bears on whether a first-derivative ("velocity") term suffices or whether jets of higher order are needed. The classical view holds that the visual system has no dedicated acceleration detectors and infers acceleration only indirectly from velocity change, consistent with poor human acceleration discrimination; even constant velocity is not perceived as constant.<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> More recent work reports preattentive sensitivity to acceleration under some conditions, and observers carry an internalised model of gravitational acceleration, so that accelerated motion consistent with gravity is judged more accurately than upward or horizontal accelerated motion.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> The evidence is therefore mixed: it partly supports the idea that higher-order change is not an independent perceptual dimension, while the gravity prior shows that any "bundling" of higher orders is selective rather than uniform.

An illustrative contrast for these questions is the difference between a continuous glissando (as in the Hindustani *meend*) and a melody of discrete notes: the former presents pitch together with an apprehended direction and rate of change as a single percept, whereas the latter presents a sequence of values whose relations must be supplied by memory. Whether that apprehended change is a distinct quality from the short-term retention of the preceding note is one of the open phenomenological questions the formal models attempt to capture.

## Open problems

- **Continuity versus discreteness.** Whether the underlying process is continuous or discrete, and at what timescale, is unresolved; a continuous representation of a changing quantity is compatible with a discrete or stepwise generation of conscious episodes, so felt continuity may be an appearance rather than a property of the substrate.
- **Validation beyond introspection.** The descriptive-formal models (Riemannian, bicone, category-theoretic) have not been tested across populations; the population-level data live in psychophysics and largely do not test those models. Individual differences — in the duration of the subjective present, and in pitch perception between observers with and without absolute pitch or amusia — limit the generalisability of single-observer reports.
- **The comparison operation.** The operation that yields the change component is underdetermined: difference, ratio and field-like structures have all been argued for in sensory comparison (see [Torgerson's conjecture](Torgerson's-Conjecture.md), [algebraic psychophysics](Algebraic-Psychophysics.md), [cross-modality matching](Cross-Modality-Matching.md)), and its form interacts with the choice of scale type.
- **Change versus retention.** Whether the perception of motion or change is a distinct constituent from the retention of recently elapsed content, or whether positing both double-counts a single phenomenon, remains debated between retentionalists and extensionalists.

## See also

- [Torgerson's conjecture](Torgerson's-Conjecture.md)
- [Algebraic psychophysics](Algebraic-Psychophysics.md)
- [Psychophysical scaling](Psychophysical-Scaling.md)
- [Ordered algebraic structures in measurement theory](Ordered-Algebraic-Structures-in-Measurement-Theory.md)
- [Cross modality matching](Cross-Modality-Matching.md)
- [Semiorder](Semiorder.md)
- [Geometry of colour perception](Geometry-of-Colour-Perception.md)
- Phenomenology ([Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/phenomenology/))
- Temporal Consciousness ([Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/consciousness-temporal/))

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Husserl, E. (1991). *On the Phenomenology of the Consciousness of Internal Time (1893–1917)* (J. B. Brough, Trans.). Dordrecht: Kluwer.
2. <a name="cite_note-2" href="#cite_ref-2">^</a> Yoshimi, J. (2007). Mathematizing phenomenology. *Phenomenology and the Cognitive Sciences*, 6(3), 271–291.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> *Is Husserl's Antinaturalism up to Date? A Critical Review of the Contemporary Attempts to Mathematize Phenomenology.* (2022). *Husserl Studies*, 38. doi:10.1007/s10743-021-09300-2. (Author per journal record.)
4. <a name="cite_note-4">^</a> <sup>*[a](#cite_ref-4_0)* *[b](#cite_ref-4_1)*</sup> Grush, R. (2005). Internal models and the construction of time: Generalizing from state estimation to trajectory estimation to address temporal features of perception, including temporal illusions. *Journal of Neural Engineering*, 2(3), S209–S218.
5. <a name="cite_note-5" href="#cite_ref-5">^</a> Kwon, O.-S., Tadin, D., & Knill, D. C. (2015). Unifying account of visual motion and position perception. *Proceedings of the National Academy of Sciences*, 112(26), 8142–8147.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Wiese, W. (2017). Predictive processing and the phenomenology of time consciousness: A hierarchical extension of Rick Grush's trajectory estimation model. In T. Metzinger & W. Wiese (Eds.), *Philosophy and Predictive Processing*. Frankfurt am Main: MIND Group.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Varela, F. J. (1999). The specious present: A neurophenomenology of time consciousness. In J. Petitot, F. J. Varela, B. Pachoud, & J.-M. Roy (Eds.), *Naturalizing Phenomenology* (pp. 266–314). Stanford: Stanford University Press.
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Yoshimi, J. (2016). *Husserlian Phenomenology: A Unifying Interpretation*. Cham: Springer.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Bogotá, J. D., & Djebbara, Z. (2023). Time-consciousness in computational phenomenology: A temporal analysis of active inference. *Neuroscience of Consciousness*, 2023(1), niad004.
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Albarracin, M., Pitliya, R. J., Ramstead, M. J. D., & Yoshimi, J. (2022). Mapping Husserlian phenomenology onto active inference. *arXiv* preprint arXiv:2208.09058. (Also in *Active Inference*, IWAI 2022, Springer CCIS.)
11. <a name="cite_note-11" href="#cite_ref-11">^</a> Petitot, J. (1999). Morphological eidetics for a phenomenology of perception. In J. Petitot, F. J. Varela, B. Pachoud, & J.-M. Roy (Eds.), *Naturalizing Phenomenology* (pp. 330–371). Stanford: Stanford University Press.
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Banega, H. M. R. (2016). *Husserl's Diagrams and Models of Immanent Temporality.* (Venue per PhilPapers record BANHDA.)
13. <a name="cite_note-13" href="#cite_ref-13">^</a> *Mathematizing Husserlian Temporality through the Asymmetric Bicone Model.* (2026). *Phenomenology and the Cognitive Sciences*. doi:10.1007/s11097-026-10141-7. (Author per journal record.)
14. <a name="cite_note-14" href="#cite_ref-14">^</a> *The Monoid-Now: A Category-Theoretic Approach to the Structure of Phenomenological Time-Consciousness.* (2023). *Frontiers in Psychology*, 14, 1237984. (Author per journal record.)
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Neisser, U. (1967). *Cognitive Psychology*. New York: Appleton-Century-Crofts.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Deutsch, D. (1970). Tones and numbers: Specificity of interference in immediate memory. *Science*, 168(3939), 1604–1605.
17. <a name="cite_note-17" href="#cite_ref-17">^</a> Williamson, V. J., McDonald, C., Deutsch, D., Griffiths, T. D., & Stewart, L. (2010). Faster decline of pitch memory over time in congenital amusia. *Advances in Cognitive Psychology*, 6, 15–22.
18. <a name="cite_note-18" href="#cite_ref-18">^</a> Näätänen, R., Paavilainen, P., Rinne, T., & Alho, K. (2007). The mismatch negativity (MMN) in basic research of central auditory processing: A review. *Clinical Neurophysiology*, 118(12), 2544–2590.
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Pöppel, E. (2009). Pre-semantically defined temporal windows for cognitive processing. *Philosophical Transactions of the Royal Society B*, 364(1525), 1887–1896.
20. <a name="cite_note-20" href="#cite_ref-20">^</a> Wang, L., Lin, X., Zhou, B., Pöppel, E., & Bao, Y. (2015). Subjective present: A window of temporal integration indexed by mismatch negativity. *Cognitive Processing*, 16(Suppl 1), 131–135.
21. <a name="cite_note-21" href="#cite_ref-21">^</a> White, P. A. (2017). The three-second "subjective present": A critical review and a new proposal. *Psychological Bulletin*, 143(7), 735–756.
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Eagleman, D. M., & Sejnowski, T. J. (2000). Motion integration and postdiction in visual awareness. *Science*, 287(5460), 2036–2038.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Patel, S. S., Ögmen, H., Bedell, H. E., & Sampath, V. (2000). Flash-lag effect: Differential latency, not postdiction. *Science*, 290(5494), 1051.
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Kolers, P. A., & von Grünau, M. (1976). Shape and color in apparent motion. *Vision Research*, 16(4), 329–335.
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Goldreich, D. (2007). A Bayesian perceptual model replicates the cutaneous rabbit and other tactile spatiotemporal illusions. *PLoS ONE*, 2(3), e333.
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Runeson, S. (1974). Constant velocity — not perceived as such. *Psychological Research*, 37(1), 3–23.
27. <a name="cite_note-27" href="#cite_ref-27">^</a> Zago, M., McIntyre, J., Senot, P., & Lacquaniti, F. (2009). Visuo-motor coordination and internal models for object interception. *Experimental Brain Research*, 192(4), 571–604.
