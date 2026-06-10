**Perceived space** (also **phenomenal space** or **experienced space**) is the spatial structure of perceptual experience: the felt manifold within which seen objects, heard sources, and bodily sensations are experienced as located. It is distinguished from *physical space* — the three‑dimensional Euclidean space of Newtonian mechanics, or a spatial slice of Minkowski spacetime — which perceived space can be regarded as approximating, and from the *neural representations* that support spatial perception. This article concerns the phenomenological object and treats physiology and computation only as explanation.

The empirical core of the subject is that perceived space is not a faithful copy of physical space: its metric properties are systematically distorted, the distortions differ between the senses, and there is no consensus that a single geometry describes even one sense across all conditions. Two themes recur and are introduced first because they cut across every modality: the dependence of all spatial percepts on a *reference frame*, and the description of a perceived location not as a sharp point but as a point carrying *uncertainty*.

## Common structure across the senses

### Dimensionality, isotropy, and anisotropy

Across modalities the space of experience is presented as at most three‑dimensional, continuous, and organised around the perceiver. Early formal treatments defined visual space as the immediate impression of the environment as a three‑dimensional manifold ordered by relations such as nearer–farther.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> The senses are unequal contributors: vision and touch deliver rich surface‑plus‑depth structure, audition resolves direction well but distance and elevation poorly, and the chemical and thermal senses contribute little independent spatial information. A full account must therefore explain dimensional *richness* as well as geometry.

A property is **isotropic** if it is the same in all directions and **anisotropic** if it varies with orientation (*anisotropy* ([Wikipedia](https://en.wikipedia.org/wiki/Anisotropy))). Perceived space is pervasively anisotropic: a physical interval can be experienced as longer in one orientation than another (for example, frontal versus in‑depth extents in vision, or across‑ versus along‑limb extents in touch). Anisotropy is one of the simplest quantitative signatures by which a perceptual geometry departs from the isotropic Euclidean ideal.

### The egocenter

If locations are specified relative to the perceiver, one may ask what the perceiver's spatial *origin* is. In vision this origin is the **egocenter** or **cyclopean eye** — the reference point from which visual directions are judged. Hering's laws of visual direction (1879) state that a point's perceived direction is referred to a single cyclopean locus rather than to either physical eye.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> The egocenter is operationalised as a point lying roughly midway on the interocular axis, located empirically as the convergence point of perceptually aligned objects at different depths.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup>

The egocenter is, however, not a sharp anatomical landmark. Its measured location varies between observers, can shift with the stimulus configuration, and depends on the relative weighting given to the two eyes; different psychophysical methods place it at slightly different points.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> It is therefore best understood as the *percept* of an origin — a small, somewhat ill‑localised region inside the head rather than a mathematical point. Analogous origins exist for other modalities (an auditory egocentre near the interaural midpoint, a body‑centred origin for action), and they need not coincide, so the perceiver's "here" is in general a loose family of modality‑specific origins rather than a single Cartesian point.

### Reference frames and coordinate transformations

A location is meaningful only relative to a **reference frame**. Frames divide into **egocentric** frames, anchored to the organism and subdividing into eye‑, head‑, trunk‑, and limb‑centred coordinates, and **allocentric** frames, anchored to the external world or to other objects independently of the perceiver's pose.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup> Maintaining a stable layout while the body moves requires continual *coordinate transformations* between frames. To a first approximation a point expressed in one egocentric frame is carried into the next by a rigid‑body map composed of a rotation $R$ and a translation $\mathbf{t}$,

$$\mathbf{x}_{\text{head}} = R(\boldsymbol{\theta}_{\text{eye}})\,\mathbf{x}_{\text{eye}} + \mathbf{t}_{\text{eye}},\qquad \mathbf{x}_{\text{world}} = R(\boldsymbol{\theta}_{\text{body}})\,\mathbf{x}_{\text{head}} + \mathbf{t}_{\text{body}},$$

so that retinal, head, and world coordinates are linked by a chain of such maps parameterised by eye, head, and body posture. The chain is illustrated below; the allocentric (world) frame is partly anchored by gravity, supplied by the balance sense.

```mermaid
flowchart LR
    R["Retinal / eye-centred"] -->|eye position| H["Head-centred"]
    H -->|head & neck posture| T["Trunk / body-centred"]
    T -->|body posture| W["World / allocentric"]
    V["Vestibular (gravity)"] -->|earth-vertical| W
    P["Proprioception"] -.->|posture estimates| H & T
```

Many spatial distortions are explained as judgements formed in an egocentric frame and then assessed against the allocentric (physical) standard; this account is invoked below for haptic and auditory direction errors.

### Active sensing and self‑motion

Localisation is frequently achieved not from instantaneous sensory data but by *moving* and exploiting the resulting changes — an active‑sensing strategy. The clearest case is auditory: a sound's static binaural cues are consistent with a whole **cone of confusion** of directions (defined under [Audition](#audition)), but rotating the head turns a front–back ambiguity into an easy left–right discrimination, halving confusions; this was first analysed by Wallach (1940) and repeatedly confirmed.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> The same logic applies elsewhere: in vision, eye and head movements update the egocenter and yield motion parallax; in olfaction, a source is approached by serial sampling across successive sniffs and head positions rather than by a single instantaneous comparison. Movement thus converts an ambiguous static estimate into a sequence whose temporal structure specifies location.

### Metric structure and its axioms

A central question is whether perceived distance behaves as a mathematical **metric**. A metric $d$ on a set of points must satisfy, for all $x,y,z$,

$$d(x,x)=0,\qquad d(x,y)=d(y,x)\ \text{(symmetry)},\qquad d(x,z)\le d(x,y)+d(y,z)\ \text{(triangle inequality)}.$$

Whether perception honours these axioms determines which geometries are admissible. Candidate structures form a hierarchy of increasing strength: topological (neighbourhood and order only), projective, **affine** (straight lines, parallelism, and ratios of lengths *along a line*, but no comparison of lengths in different directions), and full **metric** structure, within which the classical homogeneous cases are the Euclidean, hyperbolic, and elliptic geometries. A metric geometry is described locally by a Riemannian line element

$$ds^2 = \sum_{i,j} g_{ij}(\mathbf{x})\,dx^i\,dx^j,$$

whose **Gaussian curvature** $K$ classifies the homogeneous spaces: $K<0$ hyperbolic, $K=0$ Euclidean, $K>0$ elliptic. (See also [Geometry of Colour Perception](Geometry-of-Colour-Perception.md) for the parallel, and contested, use of a Riemannian metric in a perceptual quality space.)

The axioms are not guaranteed to hold. For *similarity* or conceptual spaces, Tversky (1977) demonstrated violations of all three: judged similarity is often asymmetric, an item is not always maximally similar to itself, and the triangle inequality can fail.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> As an illustrative example, the judged dissimilarity of Jamaica to Russia may exceed that of Jamaica to Cuba plus Cuba to Russia. This is a strong warning that a psychological "distance" need not be a metric; it does not, however, transfer automatically to experienced *physical* space, which is a different object. Suppes (1977) framed the question axiomatically for visual space and found the answer underdetermined rather than decisively negative, in part because tests of symmetry and the triangle inequality are confounded by the response method.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup> The metric status of perceived space is thus best treated as open. (The broader programme of stating such axioms is treated in [Ordered Algebraic Structures in Measurement Theory](Ordered-Algebraic-Structures-in-Measurement-Theory.md) and [Algebraic Psychophysics](Algebraic-Psychophysics.md).)

### The inverse problem

Behavioural and introspective data underdetermine the geometry of perceived space: the same judgements are compatible with several mappings from physical to perceptual space, an instance of the perceptual *inverse problem*.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> It is useful to separate the *intrinsic* geometry of perceived space (its internal structure, e.g. whether its triangles have an angle sum differing from $\pi$) from its *extrinsic* geometry (the transformation relating it to physical space): a percept that is merely an affine distortion of a Euclidean layout can be internally Euclidean yet extrinsically warped. Claims that perceived space "is" hyperbolic, affine, and so on should accordingly be read as model‑relative.

## Vision

Vision is the most studied case and illustrates the field's lack of closure. Because the answer depends on viewing conditions and on what is judged, it is convenient to treat several kinds of visual space rather than one.

### Binocular visual space and the alley experiments

The classical tradition asks for the geometry of perceived layout in a dark or reduced‑cue field, using the **alley experiment** introduced by Hillebrand and Blumenfeld.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> An observer fixates straight ahead while two rows of small lights recede into the distance. In the **parallel‑alley** task the observer adjusts the lights until the two rows *appear parallel*; in the **distance‑alley** task the observer instead adjusts them until the left–right separation *appears constant* at every depth. In Euclidean space the two settings coincide. They do not: parallel‑alley settings lie inside the distance‑alley settings. Luneburg (1947) argued that this dissociation implies a visual space of constant negative (hyperbolic) curvature.<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup> In a Luneburg space the line element takes the hyperbolic form (curvature $K<0$), so that, for instance, the angle sum of a triangle is less than $\pi$.

The alley result has been reproduced and extended many times, and the qualitative conclusion that visual space is curved has been robust even where the specifically hyperbolic, constant‑curvature reading has not.<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> Indow re‑examined the programme, emphasising that Luneburg's account bundles two separable assumptions — that the space has constant curvature, and that it stands in a fixed correspondence to physical space — and that the data support the constant‑curvature hypothesis only partially.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup>

### The curvature debate

Subsequent work has eroded the idea of a single fixed curvature. The operational route to curvature is the Gauss–Bonnet relation, which equates the angular excess of a geodesic triangle to the integral of curvature over its area,

$$\left(\sum_{k=1}^{3}\theta_k\right)-\pi=\iint_{T} K\,dA,$$

so that measuring the angles of large triangles in the field estimates $K$. Direct exocentric‑pointing measurements of the horizontal plane in natural environments yielded small and *variable* curvature, with its sign changing as a function of distance, rather than a fixed constant.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup> A comprehensive review concluded that no single geometry describes visual space, which is better seen as a family of geometries selected by stimulus conditions and by shifts in the subjective meaning of size and distance.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup> The history of the topic is therefore a sequence of models each repairing a defect of the last, without convergence.

### Distance versus direction

A separate thread questions whether the ingredients of a metric — perceived distances and perceived directions — belong to one space at all. Foley (1972) found that perceived visual *angles* track physical angles closely, whereas the ratio of perceived frontal to perceived in‑depth extent greatly exceeds the physical ratio, and concluded that distance and direction are computed by partly independent processes.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> The finding has been refined rather than discarded. It motivated **affine‑contraction** models, in which a perceived layout is an affine transform $\mathbf{x}'=A\mathbf{x}+\mathbf{b}$ of the physical one with the in‑depth axis compressed,

$$A=\operatorname{diag}(1,\,1,\,k),\qquad k\approx 0.5,$$

so that in‑depth extents are seen as roughly half of equivalent frontal extents.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup> It also motivated **perspective‑space** models, in which visual space is a perspective transform of Euclidean space with vanishing points at finite perceived distance, and in which distances and angles again need not form a single space.<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup>

### Pictorial space

The space seen when looking *into* a picture has, on the dominant analysis, no metric at all. Judgements of local surface attitude and depth order agree across observers only up to an **affine** transformation, and the depth dimension is *incommensurable* with the two fronto‑parallel dimensions: absolute depth is undefined while depth *differences* are meaningful.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> Formally, pictorial depth is fixed only up to an affine rescaling that may differ between scenes,

$$z' = \alpha z + \beta,\qquad \alpha>0,\ \beta\in\mathbb{R}\ \text{free},$$

so pictorial space is best described as "2 + 1"‑dimensional rather than three‑dimensional.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> As an illustrative example, the gaze or pointing finger in a portrait appears to follow the moving observer precisely because the depth structure is invariant under such transformations and so does not single out one line of sight.

## Audition

Auditory space is spatially poorer and strongly anisotropic, and its coordinate structure follows the available cues. **Azimuth** is recovered from interaural time and level differences (the duplex theory of Lord Rayleigh), **elevation** from direction‑dependent spectral filtering by the pinna, and **distance** from intensity, the direct‑to‑reverberant energy ratio, and spectral shape.<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup>

| Dimension | Principal cue | Approximate fidelity |
|---|---|---|
| Azimuth (left–right) | interaural time/level difference | high; minimum audible angle $\approx 1$–$3^\circ$ frontally |
| Elevation (up–down) | pinna spectral notches | coarse |
| Distance (radial) | intensity, reverberation, spectrum | poor; systematically biased |
| Front vs back | spectral cues; resolved by head motion | ambiguous when static |

For a spherical head of radius $a$ and sound speed $c$, the interaural time difference as a function of azimuth $\theta$ is approximately the Woodworth relation

$$\mathrm{ITD}(\theta)\approx\frac{a}{c}\,(\theta+\sin\theta).$$

Because many source directions share the same $\mathrm{ITD}$ (and interaural level difference), static binaural cues localise a source only to a **cone of confusion** — the locus of directions with constant interaural difference, symmetric about the interaural axis — which produces front–back and up–down ambiguity. As a motivational example, a small head rotation $\dot\theta$ makes $\mathrm{ITD}$ change at a rate $d\,\mathrm{ITD}/dt$ whose sign differs for frontal and rear sources, which is why turning the head resolves the ambiguity (see [Active sensing](#active-sensing-and-self-motion)).

Directional acuity is summarised by the **minimum audible angle**, smallest straight ahead (about $1$–$3^\circ$ for favourable stimuli) and degrading toward the side and rear.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup> Auditory *distance* is judged non‑veridically and is well fit by a compressive power law

$$\hat r = k\,r^{\,a},\qquad a\approx 0.4,$$

so that near sources are overestimated and far sources compressed.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> The space is also anisotropic between regions, with poorer performance behind than in front, and different tasks tap different structure: detecting a change in direction and bisecting a spatial interval dissociate, with frontal spatial bisection — but not the minimum audible angle — apparently requiring early visual calibration.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup> Auditory space is in general calibrated by, and biased toward, vision (see [Integration](#integration-across-the-senses)).

## Olfaction

Olfaction contributes the least independent spatial structure, marking the lower bound of spatial richness. Pure odorants that selectively stimulate the olfactory system are essentially *unlocalisable*: presented to one nostril, observers cannot reliably report which side was stimulated, and reliable lateralisation requires co‑activation of the somatosensory trigeminal system.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup> Such source localisation as humans achieve relies mainly on active sampling — approaching and turning toward a source across successive sniffs — rather than on simultaneous comparison between the nostrils; the lack of egocentric spatial information has been proposed as a reason humans detect changes in the olfactory scene poorly.<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> A weak simultaneous "stereo" component nonetheless exists: an internostril difference in concentration can bias the perceived direction of self‑motion, an effect governed by the internostril concentration *ratio*.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> (Taste is conventionally treated as carrying essentially no spatial layout.)

## The body model and supramodal representation

The bodily senses add a space *of* the body — its felt size and shape — and a space *within* it, alongside the external space the body occupies. The skin and deep tissues are represented in primary somatosensory cortex with grossly non‑uniform magnification, the **homunculus**, in which sensitive regions such as the lips and fingertips occupy disproportionate cortical territory; several distortions of felt body size retain this homuncular signature.<sup><a name="cite_ref-28" href="#cite_note-28">[28]</a></sup>

Crucially, the different bodily senses appear to share a common spatial substrate. Touch and pain are referred to a common representation of the body surface, such that their perceived spatial relations draw on the same body map — a **supramodal** body representation.<sup><a name="cite_ref-29" href="#cite_note-29">[29]</a></sup> This is the bodily counterpart of the common external frame onto which vision and audition are co‑registered, and it provides one concrete sense in which distinct modalities share a single coordinate system. The following sections treat the individual bodily senses against this shared backdrop.

## Balance and self‑orientation

The vestibular sense supplies self‑motion and orientation, and although it does not localise external objects it anchors the gravitational allocentric frame on which the other senses depend; its variables are intrinsically angular and translational, tying it closely to the egocentric frame. The peripheral organ detects head motion in six degrees of freedom through five sub‑organs: three roughly orthogonal **semicircular canals**, which transduce angular acceleration and deliver an angular‑velocity signal, and two **otolith organs** (utricle and saccule), which transduce linear acceleration and head orientation relative to gravity.<sup><a name="cite_ref-30" href="#cite_note-30">[30]</a></sup>

Because an otolith is a linear accelerometer, it senses the **gravito‑inertial** specific force

$$\mathbf{f} = \mathbf{a} - \mathbf{g},$$

and cannot by itself separate a translational acceleration $\mathbf{a}$ from a reorientation relative to gravity $\mathbf{g}$ — the tilt–translation ambiguity, a perceptual expression of Einstein's equivalence principle; angular‑velocity signals from the canals are required to resolve it.<sup><a name="cite_ref-31" href="#cite_note-31">[31]</a></sup> As a motivational example, a sustained forward acceleration in a car or aircraft can be felt as a backward tilt, because both produce the same specific force on the otoliths. The canals themselves act as a band‑pass filter on head rotation; in the standard linear model the sensed angular velocity $\omega_s$ relates to true angular velocity $\omega$ by

$$\frac{\omega_s(s)}{\omega(s)} = \frac{\tau_a\tau_d\,s^{2}}{(\tau_a s+1)(\tau_d s+1)},$$

so that constant‑velocity rotation is not sensed, which is why prolonged turning in darkness ceases to be felt.<sup><a name="cite_ref-32" href="#cite_note-32">[32]</a></sup>

Orientation perception is studied through the **subjective visual vertical**, in which an observer aligns a line with perceived earth‑vertical. When the body is rolled, settings are systematically biased: an underestimation of large tilts (the Aubert or A‑effect) and an overestimation of small tilts (the Müller or E‑effect).<sup><a name="cite_ref-33" href="#cite_note-33">[33]</a></sup> Such orientation and self‑motion percepts are increasingly modelled probabilistically, as Bayesian estimates that combine noisy canal and otolith signals with a prior favouring low acceleration and the upright, which connects the balance sense to the integration framework below.<sup><a name="cite_ref-34" href="#cite_note-34">[34]</a></sup>

## Somatosensory space

### Homuncular distortion and tactile distance anisotropy

A fixed physical separation between two touches is not felt as equal everywhere. In the classical Weber's illusion a given separation feels larger on more sensitive skin.<sup><a name="cite_ref-35" href="#cite_note-35">[35]</a></sup> A directional version holds on a single region: on the back of the hand, two touches separated *across* the hand are felt as roughly 40% farther apart than the same physical separation oriented *along* the hand — a marked anisotropy.<sup><a name="cite_ref-36" href="#cite_note-36">[36]</a></sup> The effect has been reproduced, with varying magnitude and orientation, at many sites including the forearm, face, and feet, and is weak or absent on the glabrous palm; these coherent, site‑dependent distortions define an internal geometry of tactile space that appears to inherit the oval, limb‑aligned shape of cortical receptive fields.<sup><a name="cite_ref-37" href="#cite_note-37">[37]</a></sup>

### Perceived magnitude versus discrimination

A precise distinction is required here, because two different psychophysical quantities are easily conflated. **Two‑point discrimination** is a *threshold* (just‑noticeable‑difference) measure: the smallest separation at which two simultaneous touches are felt as two. **Perceived tactile distance** is a *suprathreshold* magnitude: how far apart two clearly separate touches feel. The tactile anisotropy above is a suprathreshold magnitude effect, not a difference in threshold acuity.

The distinction matters because the two relate differently to the underlying scale. On a Fechnerian account, perceived magnitude is built by integrating just‑noticeable differences, so that, with Weber's law $\Delta\phi/\phi=\text{const}$,

$$\psi(\phi)=\int_{\phi_0}^{\phi}\frac{d\phi'}{\Delta\phi(\phi')}\;\propto\;\ln\!\frac{\phi}{\phi_0},$$

which would tie perceived extent tightly to local discrimination density: a region of denser just‑noticeable differences would, other things equal, yield larger perceived extent. On a Stevensian account the suprathreshold magnitude is an independent power function,

$$\psi(\phi)=k\,\phi^{\beta},$$

that need not track discrimination density at all.<sup><a name="cite_ref-38" href="#cite_note-38">[38]</a></sup> (These scaling laws are treated in [Psychophysical Scaling](Psychophysical-Scaling.md).) Empirically the two come apart — suprathreshold size estimates can be insensitive to factors that strongly affect thresholds — and the two‑point threshold is in any case a poor index of acuity because it is confounded by stimulus intensity.<sup><a name="cite_ref-39" href="#cite_note-39">[39]</a></sup> Whether the tactile anisotropy is fundamentally a discrimination‑density (Fechnerian) effect arising from receptive‑field geometry, or a suprathreshold (Stevensian) magnitude effect arising from a distorted body model, is unresolved; the careful statement is that perceived tactile distance varies systematically with skin region and orientation by an amount that is dissociable from two‑point acuity.

### Remapping into external space

Touch is first coded in a skin‑based (somatotopic) frame and must be *remapped* into an external (spatiotopic) frame to be located in the world; crossing the hands can reverse the felt temporal order of two touches, exposing the transformation between frames.<sup><a name="cite_ref-40" href="#cite_note-40">[40]</a></sup> This is the bodily instance of the egocentric–allocentric machinery introduced above.

## Temperature

Thermal sensation has little spatial resolution of its own and is conveniently grouped with touch. The thermal sense is diffuse, and localisation of warmth improves as intensity rises and spatial summation falls.<sup><a name="cite_ref-41" href="#cite_note-41">[41]</a></sup> Its spatial dependence on touch is shown by **thermal referral**: when neutral and warm (or cold) stimulators contact several fingers, the thermal quality is felt at all of them, including the neutral site, so that the *location* of a thermal sensation is borrowed from concurrent tactile stimulation, and is organised in a largely somatotopic frame.<sup><a name="cite_ref-42" href="#cite_note-42">[42]</a></sup>

## Pain

The spatial structure of pain (see [Psychophysics of Pain](Psychophysics-of-Pain.md)) is degraded relative to vision and touch, but in a way more nuanced than simple vagueness. It is useful to separate the sharp, well‑localised pain of the skin from the dull, diffuse pain of deep and internal structures.

### Cutaneous pain

Contrary to the traditional assumption that pain is poorly localised, the spatial acuity of cutaneous nociception can be high. Using nociceptive‑selective laser stimuli, researchers found a "fovea for pain" at the fingertips — higher acuity distally than proximally — that is not explained by peripheral fibre density and instead mirrors fine‑grained cortical maps.<sup><a name="cite_ref-43" href="#cite_note-43">[43]</a></sup> Whole‑body mapping shows that nociceptive two‑point acuity, like tactile acuity, varies systematically across the body.<sup><a name="cite_ref-44" href="#cite_note-44">[44]</a></sup>

### Deep and visceral pain

Deep somatic pain (from muscle, joint, tendon, and bone) and visceral pain (from the organs) are by contrast dull, aching, diffuse, and poorly localised, and are characteristically *referred* to distant, often superficial sites.<sup><a name="cite_ref-45" href="#cite_note-45">[45]</a></sup> The poor localisation has both a peripheral basis (sparse, widely overlapping receptive fields) and a central one: visceral and somatic afferents converge on shared spinal neurons, so higher centres cannot recover the true source — the convergence–projection account of referred pain.<sup><a name="cite_ref-46" href="#cite_note-46">[46]</a></sup> The diffuse, spatially uncertain quality of an ache is thus the normal phenomenology of this class of pain rather than an error.

### Localisation versus metric structure

A finding ties the two together: even where single‑point nociceptive acuity is high, judgement of the *distance between* two nociceptive stimuli is poor, much worse than for touch and poor even where pain acuity exceeds tactile acuity.<sup><a name="cite_ref-47" href="#cite_note-47">[47]</a></sup> The nociceptive system can therefore localise single points reasonably well while having degraded metric (distance) structure, consistent with a specialisation for protective localisation rather than for representing the size and layout of objects.

### Represented uncertainty versus mislocalisation

Two distinct ways in which the spatial structure of pain can be "poor" should be separated. **Mislocalisation** places the percept at the wrong location, as in referred pain. **Represented spatial uncertainty or extent** is different: the percept may not specify a sharp location at all, but fill or smear over a fuzzy region, as in the felt spread of an ache. A systematically biased point estimate is not the same as a percept that encodes its own spatial spread. Much of the physiology above explains mislocalisation and localisation *noise*; whether deep pain additionally carries a conscious representation of spatial uncertainty — a felt distribution rather than a noisy point — is comparatively little studied. The distinction connects directly to the integration framework below, in which a perceived location is naturally modelled as a point *with a variance*.

## Emotion and other feelings

Beyond pain, other affective and interoceptive feelings have a reported spatial structure on the body, though it is coarse and not characterised by a precise geometry. In topographic self‑report studies, participants colour the body regions where they feel a given emotion is activated or deactivated, yielding statistically reliable, culturally consistent **bodily maps of emotions** — anger concentrated in the upper body and hands, sadness in the chest, and so on.<sup><a name="cite_ref-48" href="#cite_note-48">[48]</a></sup> A related study mapped a broader space of subjective feelings along dimensions of bodily and mental saliency, emotionality, and controllability, situating felt sensations within both a bodily topography and an abstract "feeling space."<sup><a name="cite_ref-49" href="#cite_note-49">[49]</a></sup> This literature establishes that the felt body is a substrate for affective as well as nociceptive and tactile localisation, although the maps are obtained by self‑report rather than by the metric tasks used for the exteroceptive senses, and so support claims about topography (which region) more than about metric structure (how far apart). (Related affective constructs are treated in [Bipolarity of Valence](Bipolarity-of-Valence.md) and [Ambivalence](Ambivalence.md).)

## Integration across the senses

The senses do not maintain wholly private spaces; their estimates are referred to common coordinates and, where they overlap, combined. This section also provides the formal home for treating a perceived location as a point carrying uncertainty.

### Co‑registration and calibration

Combining modalities first requires expressing them in compatible reference frames (see [Reference frames](#reference-frames-and-coordinate-transformations)). The frames are also mutually *calibrated*: vision calibrates auditory space, touch supplies the location for thermal sensation, and the vestibular signal anchors the felt vertical. Calibration is revealed by aftereffects, in which exposure to a spatial discrepancy between two senses subsequently shifts the apparent location in one of them.

### Reliability‑weighted integration

The dominant quantitative framework treats each modality as supplying an estimate together with a measure of its reliability, and combines them to minimise variance. If cue $i$ provides an estimate $\hat s_i$ that is Gaussian about the true location $s$,

$$p(\hat s_i \mid s) = \mathcal{N}(\hat s_i;\,s,\,\sigma_i^2),$$

then, under a flat prior, the maximum‑likelihood (and Bayesian posterior‑mean) combined estimate is the precision‑weighted average

$$\hat s = \sum_i w_i\,\hat s_i,\qquad w_i = \frac{1/\sigma_i^2}{\sum_j 1/\sigma_j^2},\qquad \frac{1}{\sigma^2} = \sum_i \frac{1}{\sigma_i^2},$$

where the *precision* is the inverse variance $1/\sigma_i^2$. The combined variance is smaller than that of any single cue, $\sigma^2 \le \min_i \sigma_i^2$, so the fused percept is sharper than either input. This is precisely the "point with a variance" picture: each modality contributes a likelihood — a location with a spread — and the percept is their normalised product. The same holds in more than one dimension, with the scalar precision replaced by an inverse covariance matrix,

$$\Sigma^{-1} = \sum_i \Sigma_i^{-1},$$

so that each cue is an error *ellipse* and vision and proprioception, which are precise in different directions, combine into a tighter joint ellipse.<sup><a name="cite_ref-50" href="#cite_note-50">[50]</a></sup>

```mermaid
flowchart LR
    A["Cue A: estimate ŝ₁, variance σ₁²"] --> CI{"Common cause?"}
    B["Cue B: estimate ŝ₂, variance σ₂²"] --> CI
    CI -->|"yes — integrate"| F["Precision-weighted average ŝ, variance σ² ≤ min σᵢ²"]
    CI -->|"no — segregate"| S["Separate percepts"]
    F --> P["Unified spatial percept"]
    S --> P
```

The framework is well supported for spatial estimation. Visual–haptic estimates of size and position are combined close to this statistically optimal way, with the weights tracking experimentally manipulated reliabilities.<sup><a name="cite_ref-51" href="#cite_note-51">[51]</a></sup> The same logic was reviewed as a general principle of robust perception and of uncertainty in neural coding.<sup><a name="cite_ref-52" href="#cite_note-52">[52]</a></sup> The **ventriloquist effect** is the audio‑visual case: vision usually dominates sound localisation because it is the more reliable spatial cue, but when vision is degraded the weighting reverses and sound can capture vision — as reliability weighting predicts, rather than vision simply always prevailing.<sup><a name="cite_ref-53" href="#cite_note-53">[53]</a></sup> On this reading the spatial vagueness of pain is not a separate phenomenon but a wide likelihood (large $\sigma^2$), which both blurs its own localisation and gives it little weight when fused with vision or touch.

The optimality is, however, only approximate. A large pre‑registered study of audio‑visual spatial integration found that observers reduced their variance as predicted but weighted vision more strongly than strict maximum‑likelihood estimation requires, and the precision‑weighting assumption is debated.<sup><a name="cite_ref-54" href="#cite_note-54">[54]</a></sup> The model is therefore best treated as a strong idealisation rather than an exact law.

### Causal inference

Fusing two estimates is appropriate only if they share a common cause. **Causal‑inference** models add this prior step: the perceptual system effectively estimates the probability that two signals arise from the same location, with a latent cause variable $C$,

$$p(C \mid \hat s_1, \hat s_2) \propto p(\hat s_1, \hat s_2 \mid C)\,p(C),$$

and integrates when a common cause is probable but segregates the estimates when it is not, which is why fusion breaks down at large spatial disparity.<sup><a name="cite_ref-55" href="#cite_note-55">[55]</a></sup> This generalises simple reliability weighting and predicts the limits of integration.

## Open problems

- **No single geometry.** Even for vision the weight of evidence is that no one geometry holds across conditions; a complete account may take the form of a theory of *which* structure applies *when* rather than one metric.
- **Metric status unresolved.** Whether felt spatial distance satisfies symmetry and the triangle inequality is open; similarity spaces demonstrably violate them, but the transfer of that result to experienced physical space is not straightforward and direct tests are confounded.
- **Underdetermination.** Behavioural data underdetermine the geometry, so model‑relative claims are the most that the evidence licenses.
- **Task, context, and scale dependence.** Distances versus angles, reduced‑ versus full‑cue viewing, near versus far, and the spatial scale of the stimulus all change the apparent structure; this dependence is itself a fact to be explained, not merely noise.
- **Phenomenology versus computation.** Much of the integration and reference‑frame evidence characterises spatial *computation*; this article concerns experienced space, and the two need not coincide.

## See also

- [Geometry of Colour Perception](Geometry-of-Colour-Perception.md)
- [Psychophysics of Pain](Psychophysics-of-Pain.md)
- [Cross Modality Matching](Cross-Modality-Matching.md)
- [Psychophysical Scaling](Psychophysical-Scaling.md)
- [Algebraic Psychophysics](Algebraic-Psychophysics.md)
- [Ordered Algebraic Structures in Measurement Theory](Ordered-Algebraic-Structures-in-Measurement-Theory.md)
- Visual space ([Wikipedia](https://en.wikipedia.org/wiki/Visual_space))
- Multisensory integration ([Wikipedia](https://en.wikipedia.org/wiki/Multisensory_integration))
- Sound localization ([Wikipedia](https://en.wikipedia.org/wiki/Sound_localization))
- Vestibular system ([Wikipedia](https://en.wikipedia.org/wiki/Vestibular_system))

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Hardy, L. H., Rand, G., & Rittler, M. C. (1951). *The Geometry of Binocular Space Perception*. Knapp Memorial Laboratories, Columbia University.
2. <a name="cite_note-2" href="#cite_ref-2">^</a> Hering, E. (1879/1942). *Spatial Sense and Movements of the Eyes*. American Academy of Optometry.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Howard, I. P., & Templeton, W. B. (1966). *Human Spatial Orientation*. Wiley.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Ono, H., Mapp, A. P., & Howard, I. P. (2002). The cyclopean eye in vision: The new and old data continue to hit you right between the eyes. *Vision Research*, 42(10), 1307–1324.
5. <a name="cite_note-5" href="#cite_ref-5">^</a> Klatzky, R. L. (1998). Allocentric and egocentric spatial representations: Definitions, distinctions, and interconnections. In *Spatial Cognition* (pp. 1–17). Springer.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Wallach, H. (1940). The role of head movements and vestibular and visual cues in sound localization. *Journal of Experimental Psychology*, 27(4), 339–368; see also Wightman, F. L., & Kistler, D. J. (1999). Resolution of front–back ambiguity in spatial hearing by listener and source movement. *JASA*, 105(5), 2841–2853.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Tversky, A. (1977). Features of similarity. *Psychological Review*, 84(4), 327–352.
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Suppes, P. (1977). Is visual space Euclidean? *Synthese*, 35(4), 397–421.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Hatfield, G. (2003). Representation and constraints: The inverse problem and the structure of visual space. *Acta Psychologica*, 114(3), 355–378.
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Blumenfeld, W. (1913). Untersuchungen über die scheinbare Größe im Sehraume. *Zeitschrift für Psychologie*, 65, 241–404.
11. <a name="cite_note-11" href="#cite_ref-11">^</a> Luneburg, R. K. (1947). *Mathematical Analysis of Binocular Vision*. Princeton University Press; Luneburg, R. K. (1950). The metric of binocular visual space. *JOSA*, 40(10), 627–642.
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Reproductions and extensions include Hardy, Rand & Rittler (1951); Zajaczkowska, A. (1956). Experimental test of Luneburg's theory. *JOSA*, 46(7), 514–527; Shipley, T. (1957). *JOSA*, 47(9), 795–803; Indow, T., Inoue, E., & Matsushima, K. (1962). *Japanese Psychological Research*; Battro, A. M., di Pierro Netto, S., & Rozenstraten, R. J. A. (1976). *Perception*, 5, 9–23.
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Indow, T. (1991). A critical review of Luneburg's model with regard to global structure of visual space. *Psychological Review*, 98(3), 430–453; Indow, T. (2004). *The Global Structure of Visual Space*. World Scientific.
14. <a name="cite_note-14" href="#cite_ref-14">^</a> Koenderink, J. J., van Doorn, A. J., & Lappin, J. S. (2000). Direct measurement of the curvature of visual space. *Perception*, 29(1), 69–79.
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Wagner, M. (2006). *The Geometries of Visual Space*. Lawrence Erlbaum.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Foley, J. M. (1972). The size–distance relation and intrinsic geometry of visual space: Implications for processing. *Vision Research*, 12(2), 323–332.
17. <a name="cite_note-17" href="#cite_ref-17">^</a> Wagner, M. (1985). The metric of visual space. *Perception & Psychophysics*, 38(6), 483–495.
18. <a name="cite_note-18" href="#cite_ref-18">^</a> Erkelens, C. J. (2015). The perspective structure of visual space. *i‑Perception*, 6(5); Erkelens, C. J. (2017). Perspective space as a model for distance and size perception. *i‑Perception*, 8(6).
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Todd, J. T., Oomes, A. H. J., Koenderink, J. J., & Kappers, A. M. L. (2001). On the affine structure of perceptual space. *Psychological Science*, 12(3), 191–196.
20. <a name="cite_note-20" href="#cite_ref-20">^</a> Koenderink, J. J., van Doorn, A. J., & Wagemans, J. (2018). Geometry of pictorial relief. *Annual Review of Vision Science*, 4, 451–474.
21. <a name="cite_note-21" href="#cite_ref-21">^</a> Rayleigh, Lord (1907). On our perception of sound direction. *Philosophical Magazine*, 13(74), 214–232 (duplex theory).
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Mills, A. W. (1958). On the minimum audible angle. *Journal of the Acoustical Society of America*, 30(4), 237–246.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Zahorik, P., Brungart, D. S., & Bronkhorst, A. W. (2005). Auditory distance perception in humans: A summary of past and present research. *Acta Acustica united with Acustica*, 91(3), 409–420.
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Aggius‑Vella, E., Gori, M., Animali, S., Campus, C., & Aktan, A. (2020). Comparison of auditory spatial bisection and minimum audible angle in front, lateral, and back space. *Scientific Reports*, 10, 6279; Gori, M., Sandini, G., & Burr, D. (2014). Task‑dependent calibration of auditory spatial perception through environmental visual observation. *Frontiers in Systems Neuroscience*, 8, 34.
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Croy, I., et al. (2014). Human olfactory lateralization requires trigeminal activation. *NeuroImage*, 98, 289–295.
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Sela, L., & Sobel, N. (2010). Human olfaction: A constant state of change‑blindness. *Experimental Brain Research*, 205(1), 13–29.
27. <a name="cite_note-27" href="#cite_ref-27">^</a> *Humans navigate with stereo olfaction* (2020). *PNAS*, 117(27) (authorship not verified during drafting).
28. <a name="cite_note-28" href="#cite_ref-28">^</a> Penfield, W., & Boldrey, E. (1937). Somatic motor and sensory representation in the cerebral cortex. *Brain*, 60, 389–443; Longo, M. R., Azañón, E., & Haggard, P. (2010). More than skin deep: Body representation beyond primary somatosensory cortex. *Neuropsychologia*, 48(3), 655–668.
29. <a name="cite_note-29" href="#cite_ref-29">^</a> Mancini, F., Longo, M. R., Iannetti, G. D., & Haggard, P. (2011). A supramodal representation of the body surface. *Neuropsychologia*, 49(5), 1194–1201.
30. <a name="cite_note-30" href="#cite_ref-30">^</a> Cullen, K. E. (2012). The vestibular system: Multimodal integration and encoding of self‑motion for motor control. *Trends in Neurosciences*, 35(3), 185–196.
31. <a name="cite_note-31" href="#cite_ref-31">^</a> Merfeld, D. M., Zupan, L., & Peterka, R. J. (1999). Humans use internal models to estimate gravity and linear acceleration. *Nature*, 398, 615–618; Angelaki, D. E., et al. (2004). *Nature*, 430, 560–564.
32. <a name="cite_note-32" href="#cite_ref-32">^</a> Merfeld, D. M. (1995). Modeling the vestibulo‑ocular reflex of the squirrel monkey during eccentric rotation and roll tilt. *Experimental Brain Research*, 106, 123–134.
33. <a name="cite_note-33" href="#cite_ref-33">^</a> Aubert, H. (1861) and Müller, G. E. (1916), as reviewed in Dieterich, M., & Brandt, T. (2019). Perception of verticality and vestibular disorders of balance and falls. *Frontiers in Neurology*, 10, 172.
34. <a name="cite_note-34" href="#cite_ref-34">^</a> MacNeilage, P. R., Banks, M. S., Berger, D. R., & Bülthoff, H. H. (2007/2008). A vestibular sensation: Probabilistic approaches to spatial perception. *Biological Cybernetics* / related (authorship and year to be verified).
35. <a name="cite_note-35" href="#cite_ref-35">^</a> Weber, E. H. (1834/1996). *De Tactu* / *On the Sense of Touch*. Academic Press.
36. <a name="cite_note-36" href="#cite_ref-36">^</a> Longo, M. R., & Haggard, P. (2011). Weber's illusion and body shape: Anisotropy of tactile size perception on the hand. *Journal of Experimental Psychology: Human Perception and Performance*, 37(3), 720–726.
37. <a name="cite_note-37" href="#cite_ref-37">^</a> Longo, M. R., & Golubova, O. (2017). Mapping the internal geometry of tactile space. *JEP: HPP*, 43(10), 1815–1827; Miller, L. E., Longo, M. R., & Saygin, A. P. (2018). Tactile distance illusions reflect a coherent stretch of tactile space. *PNAS*, 115(6), 1311–1316.
38. <a name="cite_note-38" href="#cite_ref-38">^</a> Fechner, G. T. (1860). *Elemente der Psychophysik*. Breitkopf & Härtel; Stevens, S. S. (1957). On the psychophysical law. *Psychological Review*, 64(3), 153–181.
39. <a name="cite_note-39" href="#cite_ref-39">^</a> Craig, J. C., & Johnson, K. O. (2000). The two‑point threshold: Not a measure of tactile spatial resolution. *Current Directions in Psychological Science*, 9(1), 29–32; Tong, J., Mao, O., & Goldreich, D. (2013). *Frontiers in Human Neuroscience*, 7, 579.
40. <a name="cite_note-40" href="#cite_ref-40">^</a> Azañón, E., & Haggard, P. (2009). Somatosensory processing and body representation. *Cortex*, 45(9), 1078–1084.
41. <a name="cite_note-41" href="#cite_ref-41">^</a> Cain, W. S. (1973). Spatial discrimination of cutaneous warmth. *American Journal of Psychology*, 86(1), 169–181; Stevens, J. C., & Marks, L. E. (1973). Spatial summation of warmth. *American Journal of Psychology*, 86(2), 251–267.
42. <a name="cite_note-42" href="#cite_ref-42">^</a> Green, B. G. (1977). Localization of thermal sensation: An illusion and synthetic heat. *Perception & Psychophysics*, 22(4), 331–337; Ho, H.‑N., et al. (2010). Somatotopic or spatiotopic? *Attention, Perception, & Psychophysics*, 72(6), 1666–1675.
43. <a name="cite_note-43" href="#cite_ref-43">^</a> Mancini, F., Sambo, C. F., Ramirez, J. D., Bennett, D. L. H., Haggard, P., & Iannetti, G. D. (2013). A fovea for pain at the fingertips. *Current Biology*, 23(6), 496–500.
44. <a name="cite_note-44" href="#cite_ref-44">^</a> Mancini, F., Bauleo, A., Cole, J., Lui, F., Porro, C. A., Haggard, P., & Iannetti, G. D. (2014). Whole‑body mapping of spatial acuity for pain and touch. *Annals of Neurology*, 75(6), 917–924.
45. <a name="cite_note-45" href="#cite_ref-45">^</a> Cervero, F., & Laird, J. M. A. (1999). Visceral pain. *The Lancet*, 353(9170), 2145–2148.
46. <a name="cite_note-46" href="#cite_ref-46">^</a> Ruch, T. C. (1961). Pathophysiology of pain. In *Neurophysiology* (convergence–projection theory of referred pain).
47. <a name="cite_note-47" href="#cite_ref-47">^</a> Mancini, F., Steinitz, H., Steckelmacher, J., Iannetti, G. D., & Haggard, P. (2015). Poor judgment of distance between nociceptive stimuli. *Cognition*, 143, 41–47.
48. <a name="cite_note-48" href="#cite_ref-48">^</a> Nummenmaa, L., Glerean, E., Hari, R., & Hietanen, J. K. (2014). Bodily maps of emotions. *PNAS*, 111(2), 646–651.
49. <a name="cite_note-49" href="#cite_ref-49">^</a> Nummenmaa, L., Hari, R., Hietanen, J. K., & Glerean, E. (2018). Maps of subjective feelings. *PNAS*, 115(37), 9198–9203.
50. <a name="cite_note-50" href="#cite_ref-50">^</a> van Beers, R. J., Sittig, A. C., & Denier van der Gon, J. J. (1999). Integration of proprioceptive and visual position information: An experimentally supported model. *Journal of Neurophysiology*, 81(3), 1355–1364.
51. <a name="cite_note-51" href="#cite_ref-51">^</a> Ernst, M. O., & Banks, M. S. (2002). Humans integrate visual and haptic information in a statistically optimal fashion. *Nature*, 415, 429–433.
52. <a name="cite_note-52" href="#cite_ref-52">^</a> Ernst, M. O., & Bülthoff, H. H. (2004). Merging the senses into a robust percept. *Trends in Cognitive Sciences*, 8(4), 162–169; Knill, D. C., & Pouget, A. (2004). The Bayesian brain: The role of uncertainty in neural coding and computation. *Trends in Neurosciences*, 27(12), 712–719.
53. <a name="cite_note-53" href="#cite_ref-53">^</a> Alais, D., & Burr, D. (2004). The ventriloquist effect results from near‑optimal bimodal integration. *Current Biology*, 14(3), 257–262.
54. <a name="cite_note-54" href="#cite_ref-54">^</a> Meijer, D., Veselič, S., Calafiore, C., & Noppeney, U. (2019). Integration of audiovisual spatial signals is not consistent with maximum likelihood estimation. *Cortex*, 119, 74–88.
55. <a name="cite_note-55" href="#cite_ref-55">^</a> Körding, K. P., Beierholm, U., Ma, W. J., Quartz, S., Tenenbaum, J. B., & Shams, L. (2007). Causal inference in multisensory perception. *PLoS ONE*, 2(9), e943.

*Editorial note (to be removed before publication): a few citations are not fully verified — reference 27 (stereo olfaction, PNAS 2020) is cited by title because authorship was not confirmed; reference 34 (probabilistic vestibular) has uncertain author/year; and the historical attributions (Hering 1879, Aubert 1861, Müller 1916, Rayleigh 1907, Weber 1834, Fechner 1860, Ruch 1961) are given from standard secondary summaries.*
