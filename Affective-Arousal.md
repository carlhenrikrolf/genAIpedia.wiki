**Affective arousal** is the activation or intensity dimension of emotional experience, conventionally paired with [[Bipolarity of Valence|valence]] to define the two-dimensional space of core affect. It is distinguished from *wakeful arousal* (level of consciousness, from coma to full alertness) and from *autonomic arousal* (sympathetic and parasympathetic outflow to peripheral organs), with which it is frequently conflated. Satpute and colleagues review the three varieties and argue that their neural bases have not been shown to coincide, proposing an integrated reference space in which brainstem and cortical contributions are coordinated but not identical across varieties.<sup><a name="cite_ref-1_0" href="#cite_note-1">[1]</a></sup>

The construct is central to affective science yet unusually contested. Its measurement is predominantly verbal; its peripheral physiological correlates fractionate; its historical definition as energy mobilization has been abandoned without a settled replacement; and the dimensional model in which it is embedded is itself disputed. This article surveys these strands and their consequences for attempts to identify arousal-like variables in artificial systems.

```mermaid
flowchart TD
    A["Arousal (umbrella term)"] --> B["Wakeful arousal<br/>level of consciousness"]
    A --> C["Autonomic arousal<br/>sympathetic and parasympathetic outflow"]
    A --> D["Affective arousal<br/>activation dimension of core affect"]
    B --> B1["EEG spectral state<br/>behavioural responsiveness"]
    C --> C1["Electrodermal activity<br/>heart rate, pupil, pre-ejection period"]
    D --> D1["SAM ratings, Affect Grid<br/>emotion-word similarity judgments"]
    D -.->|"partial convergence"| C1
    C -.->|"interoceptive access"| D1
```

## Terminology and scope

### Three varieties

The term *arousal* ([Wikipedia](https://en.wikipedia.org/wiki/Arousal)) is used in at least three technical senses that dissociate empirically.

| Variety | Prototypical operationalization | Typical timescale | Primary literature |
|---|---|---|---|
| Wakeful | EEG spectral state; behavioural responsiveness; clinical coma scales | Minutes to hours | Sleep and consciousness science |
| Autonomic | Skin conductance, heart rate, pupil diameter, catecholamines, cortisol | Seconds to minutes | Psychophysiology |
| Affective | Self-Assessment Manikin, Affect Grid, emotion-word ratings | Seconds | Affective science |

Satpute and colleagues note that the role of brainstem nuclei in arousal remains poorly characterized in humans, and that the default mode network is implicated across all three varieties, which complicates attempts to assign each variety a distinct substrate.<sup><a name="cite_ref-1_1" href="#cite_note-1">[1]</a></sup> A fourth sense, sexual arousal, has its own largely separate literature and is not treated here.

### Relation to intensity and to valence

In the motivational priming account developed by Lang and Bradley, valence indexes *which* motivational system is engaged — appetitive or defensive — and arousal indexes *how strongly*. On this reading arousal is not an independent dimension but the magnitude of a motivational activation vector $m \in \mathbb{R}^n$:

```math
a = \lVert m \rVert, \qquad v = \mathrm{sgn}\langle m, u \rangle
```

for an appetitive–defensive contrast direction $u$. This makes affective arousal an unsigned magnitude with a natural floor at $m = 0$, a scale type distinct from the bipolar structure attributed to valence (see [[Bipolarity of Valence]] and [[Asymmetries in Valence]]). The polar reading is in tension with the Cartesian presentation of the circumplex, in which arousal is an axis orthogonal to valence rather than a radius.

## Historical development

### Activation theory: arousal as energy mobilization

The classical definition is explicitly metabolic. Duffy defined activation as the level of energy mobilization available to the organism,<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> and Malmo advanced activation as a unitary neuropsychological dimension.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> The proposed mechanism was the sympatho-adrenal emergency reaction described by Cannon: catecholamine release driving glycogenolysis and lipolysis, raised cardiac output, redistribution of blood from viscera to skeletal muscle, bronchodilation, pupillary dilation, and inhibition of digestion.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> Centrally, Moruzzi and Magoun's demonstration that brainstem reticular stimulation activates the electroencephalogram supplied a neural counterpart.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup>

Unidimensional activation theory was subsequently abandoned for reasons detailed below, but the energy-mobilization definition persists in encyclopedic and textbook summaries, which typically define arousal through the ascending reticular activating system together with autonomic and endocrine activation.

### The circumplex and the semantic turn

The dimensional model that replaced activation theory was not derived from physiology. Schlosberg's analyses of facial-expression ratings and Osgood's semantic differential, which recovered evaluation, potency and activity factors from ratings of concepts on bipolar adjective scales,<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> established a tradition of factor-analysing verbal material. Mehrabian and Russell's pleasure–arousal–dominance model inherited these three factors,<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> and Russell's circumplex retained the first two, deriving a circular configuration from similarity judgments, category sorting, and circular-ordering tasks on emotion terms.<sup><a name="cite_ref-8_0" href="#cite_note-8">[8]</a></sup>

Two features of this derivation bear on later disputes. Participants were not supplied with axes; multidimensional scaling returns a configuration, and dimensionality and axis labels are chosen at the interpretation stage. And the dropping of dominance was a parsimony decision rather than a demonstration that only two dimensions exist.

## Measurement

### Self-report instruments

The dominant instruments are verbal or pictographic. The Self-Assessment Manikin provides nine-point pictographic scales for valence, arousal and dominance,<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> and supplies the normative ratings attached to the International Affective Picture System, the International Affective Digital Sounds, and the Affective Norms for English Words. For momentary states, the Affect Grid offers a single nine-by-nine item.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> Large lexical norming sets such as Warriner and colleagues' ratings for nearly fourteen thousand English lemmas<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup> extend the same method to the lexicon.

The methodological consequence is that most published arousal measurements are ratings, not recordings. Studies combining induction with peripheral physiology form a minority of the literature.

### Peripheral physiological indices

Where physiology is recorded, electrodermal activity is the index of choice, because sudomotor innervation is purely sympathetic and therefore free of the dual-innervation ambiguity affecting cardiac measures.

| Measure | Innervation | Reported association | Note |
|---|---|---|---|
| Skin conductance response magnitude | Sympathetic (cholinergic sudomotor) | Arousal ratings | Canonical arousal index |
| Corrugator and zygomaticus EMG | Somatic facial | Valence ratings | Canonical valence index |
| Heart rate change | Dual (sympathetic and vagal) | Inconsistent | Deceleration to unpleasant stimuli in some designs |
| Pupil diameter | Dual | Arousal ratings | Also tracks cognitive load |
| Startle eyeblink potentiation | Somatic reflex | Valence, modulated by arousal | Defensive-system probe |

Lang, Greenwald, Bradley and Hamm presented pictures varying in rated valence and arousal for six seconds while recording facial electromyography, heart rate and skin conductance, and reported covariation between facial expression and valence judgments, and between skin conductance magnitude and arousal ratings.<sup><a name="cite_ref-12_0" href="#cite_note-12">[12]</a></sup> The frequently quoted correlations, on the order of $r = -.90$ for corrugator with valence and $r = .81$ for skin conductance with arousal, are computed across stimulus means; aggregation at the stimulus level inflates such coefficients relative to trial-level or within-subject coupling. Bradley and colleagues later characterized pupil dilation as a further index of emotional arousal and autonomic activation.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup>

### Convergence and fractionation

Lacey's response-fractionation findings established that arousal indices intercorrelate weakly and can move in opposite directions — heart rate decelerating during environmental intake while electrodermal activity rises.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup> Berntson, Cacioppo and Quigley formalized the structural reason: the modes of autonomic control do not lie on a single parasympathetic-to-sympathetic continuum but distribute in a two-dimensional space admitting reciprocal, coactive, coinhibitory and uncoupled patterns.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup> A single scalar "arousal level" is therefore not recoverable from peripheral measurement even in principle.

## Neurobiology

### Diffuse neuromodulatory systems

Within-waking arousal is implemented largely by broadcast neuromodulation rather than by changes in fuel supply. The locus coeruleus supplies noradrenaline and the basal forebrain acetylcholine to cortical targets with limited topographic specificity; Aston-Jones and Cohen's adaptive gain theory casts the noradrenergic contribution as modulation of the slope of neuronal input–output functions.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> McCormick, Nestvogel and He review the resulting rapid variations in waking state and their behavioural consequences.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup> The electrophysiological signature is cortical desynchronization: a shift of spectral power from low to high frequencies, accompanied by membrane depolarization, reduced membrane-potential variance and decorrelation of population activity.

The metabolic picture does not support a supply-side reading of within-waking arousal. Total cerebral perfusion is homeostatically regulated, with neurovascular coupling redistributing regional flow rather than raising the global budget, and task-evoked increases in the cerebral metabolic rate of oxygen are modest. Global reductions in brain energy are observed across the wake–sleep and anaesthesia axis, that is, for wakeful rather than affective arousal.

### Intensity coding independent of valence

The strongest evidence that affective arousal is separable from valence at the neural level comes from intensity–valence dissociations. Anderson and colleagues reported that amygdala responses tracked odour intensity while orbitofrontal responses tracked pleasantness,<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup> a pattern reproduced in gustation. See [[Reward Brain Areas]] and [[Common Neuroeconomic Currency]] for the valence side of this division.

### Arousal-biased competition

Mather and Sutherland proposed that arousal does not raise processing capacity uniformly but biases competition: high-priority representations are amplified and low-priority representations suppressed.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> The glutamate amplifies noradrenergic effects (GANE) model supplies a candidate mechanism in which local noradrenaline release creates hotspots of excitation around already-active representations.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> The prediction is multiplicative and signed: enhancement above baseline for prioritized items, suppression below baseline for the rest.

### Memory modulation

Arousal at encoding enhances later retention through amygdala-dependent modulation of consolidation. Cahill and colleagues showed that β-adrenergic blockade with propranolol abolishes the memory advantage for emotionally arousing narrative material without affecting neutral material,<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup> and McGaugh's review situates this within a general account of amygdala modulation of consolidation in other memory systems.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup>

## Functional relationships

### The inverted-U and its critics

The relation between arousal and performance is conventionally described by the Yerkes–Dodson law ([Wikipedia](https://en.wikipedia.org/wiki/Yerkes%E2%80%93Dodson_law)), with best performance at intermediate arousal. Mechanistic support at the level of cortical state comes from McGinley and colleagues, who identified a membrane-potential signature of optimal states for sensory detection at intermediate pupil-linked arousal.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup>

The historiographic status of the law is nonetheless poor. Teigen traced its transformation from a claim about stimulus strength and habit formation for tasks of varying discrimination difficulty into claims about punishment, reward, motivation, drive, arousal, anxiety, tension or stress acting on learning, performance, problem-solving, coping or memory, with these substitutions rarely made explicit and often misattributed to the original authors; he argued that the law's plasticity reflects the vagueness of the underlying concepts.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup> Hanoch and Vitouch argued further that the collapsed version is too simple to capture the relation between cognitive functions and emotional arousal, and that arousal should not be conceptualized as unidimensional.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup>

### Attentional narrowing

Easterbrook's cue-utilization hypothesis holds that increasing arousal reduces the range of cues employed.<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> The narrowing account is compatible with arousal-biased competition and predicts that high affective arousal shortens rather than extends deliberation — a directional prediction that separates arousal from effort or cognitive control.

## Dimensionality of affective space

```mermaid
timeline
    title Claimed dimensionality of affective space
    1954 : Schlosberg : pleasantness and activation
    1957 : Osgood et al. : evaluation, potency, activity
    1974 : Mehrabian and Russell : pleasure, arousal, dominance
    1980 : Russell : circumplex, two dimensions
    1985 : Watson and Tellegen : rotated to positive and negative activation
    2007 : Fontaine et al. : four dimensions
    2017 : Cowen and Keltner : 27 categories with gradients
```

### Rotation indeterminacy

A circumplex fixes a plane, not a set of axes. If $X \in \mathbb{R}^{n \times 2}$ is a configuration recovered from similarity data, then $XR$ for any $R \in O(2)$ reproduces the same interpoint distances. Watson and Tellegen's positive-activation and negative-activation axes are approximately a $45^\circ$ rotation of Russell's valence and arousal axes,<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> and the ensuing dispute over the correct rotation<sup><a name="cite_ref-28" href="#cite_note-28">[28]</a></sup> cannot be settled from similarity data alone. External constraints — the differential loading of electrodermal and electromyographic measures reported by Lang and colleagues<sup><a name="cite_ref-12_1" href="#cite_note-12">[12]</a></sup> — are what license placing the axes at valence and arousal rather than elsewhere in the plane. Analogous identification problems in perceptual spaces are treated in [[Perceived Space]] and [[Torgerson's Conjecture]].

### Four-dimensional proposals

Fontaine, Scherer, Roesch and Ellsworth argued that four dimensions are needed to represent similarities and differences in the meaning of emotion words across three languages, in decreasing order of importance: evaluation-pleasantness, potency-control, activation-arousal, and unpredictability. The dimensions were derived from the applicability of 144 features covering appraisals of events, psychophysiological changes, motor expressions, action tendencies, subjective experience and emotion regulation.<sup><a name="cite_ref-29_0" href="#cite_note-29">[29]</a></sup> Arousal ranks third in this solution.

The programme was extended through the GRID instrument — twenty-four emotion terms crossed with 142 features — with results reported for 34 samples across 27 countries and 24 languages, again yielding a four-dimensional structure of valence, power, arousal and novelty.<sup><a name="cite_ref-30_0" href="#cite_note-30">[30]</a></sup> Gillioz and colleagues extended the mapping beyond the original term set.<sup><a name="cite_ref-31" href="#cite_note-31">[31]</a></sup>

Several qualifications apply. The GRID collection was a distributed collaboration using a single instrument, which establishes cross-cultural generalization within a method rather than replication across methods. The feature set operationalizes Scherer's component process model, in which novelty and predictability are appraisal checks, so recovery of a novelty dimension is not independent of the theory that generated the items; a chapter in the sourcebook volume addresses this directly, asking whether the novelty dimension is a method artifact or a basic dimension.<sup><a name="cite_ref-30_1" href="#cite_note-30">[30]</a></sup> Adoption outside the originating group has been limited: reviews of affective computing report that the fourth dimension is rarely used and that most work employs valence and arousal only.

### Semantic space theory

Cowen and Keltner analysed reports of states elicited by 2,185 short evocative videos and concluded that 27 varieties of reported emotional experience are required, that reported experience is better captured by categories such as amusement than by ratings on widely measured affective dimensions including valence and arousal, and that categories are linked by smooth gradients rather than sharp boundaries.<sup><a name="cite_ref-32" href="#cite_note-32">[32]</a></sup> The generalized framework treats emotional behaviour as high dimensional, involving upwards of twenty-five distinct kinds of emotion across experience, expression and neural processing.<sup><a name="cite_ref-33" href="#cite_note-33">[33]</a></sup>

The estimand differs from that of the circumplex tradition. Where Russell and Fontaine seek a parsimonious representation of semantic similarity, Cowen and Keltner count dimensions of inter-rater agreement that survive cross-validation. The recovered dimensions are categories rather than bipolar axes, so the result is not a competing set of axes. Critics note that the count is bounded above by the number of response options supplied and that forced-choice formats raise response consistency; an exchange with Barrett and colleagues addresses these objections directly.<sup><a name="cite_ref-34" href="#cite_note-34">[34]</a></sup>

## Critiques of arousal as a construct

### Unidimensionality

Thayer's two-factor account distinguishes energetic arousal (energy–tiredness) from tense arousal (tension–calmness),<sup><a name="cite_ref-35" href="#cite_note-35">[35]</a></sup> and Schimmack and Reisenzein argued that these are not simply rotations of valence and activation.<sup><a name="cite_ref-36" href="#cite_note-36">[36]</a></sup> If correct, the single activation axis of the circumplex is a projection of a two-dimensional activation subspace.

### Autonomic specificity

Kreibig's review of 134 experimental studies found considerable autonomic response specificity across emotion subtypes rather than undifferentiated arousal, with positive emotions dividing between those that raise autonomic activity (joy, happiness) and those that lower it (contentment, relief, love).<sup><a name="cite_ref-37" href="#cite_note-37">[37]</a></sup> Siegel and colleagues' meta-analysis of 202 studies found that emotion categories are not reliably distinguished by autonomic fingerprints and interpreted within-category variation as a substantive feature rather than measurement error.<sup><a name="cite_ref-38" href="#cite_note-38">[38]</a></sup> Both results undercut a simple mapping from a scalar arousal state to a peripheral profile.

### Constructionist critique

On psychological construction accounts, core affect including its arousal component is a low-dimensional summary constructed from interoceptive and allostatic signals rather than read off a physiological variable. Schachter and Singer's two-factor experiment, in which undifferentiated peripheral activation was reported as different emotions depending on context,<sup><a name="cite_ref-39" href="#cite_note-39">[39]</a></sup> is the historical antecedent. A consequence relevant to [[Phenomenology–Report Dissociation]] is that arousal reports may index the construction process rather than any peripheral state.

## Arousal in artificial systems

### Recovery of the circumplex in language models

Analyses of emotion representations in large language models report principal components aligning with valence and arousal. Sofroniew and colleagues extracted vectors for 171 emotion concepts from a frontier model, found the first principal component correlating with valence and a further component corresponding to arousal, and validated a model-generated rating scheme against human pleasure-arousal-dominance norms.<sup><a name="cite_ref-40" href="#cite_note-40">[40]</a></sup> Related work reports low-dimensional emotional manifolds in hidden states that are stable across layers and languages and manipulable by learned interventions.

Two observations qualify what such results establish. First, the validation targets are norming datasets from the self-report tradition, so the structure recovered is the semantic circumplex; a model trained on text would be expected to reproduce it. Second, there is no counterpart to the physiological tier, so the rotation indeterminacy described above is inherited unresolved. A recovered second component is a plane-basis choice, not an identified arousal axis.

Evidence on relative recoverability is mixed but suggestive. Regression of affective norms onto static embedding geometry has reported valence as the best-fit dimension, dominance intermediate, and arousal weakest.

### Absence of an energetic analogue

Attempts to identify an arousal analogue by way of resource expenditure encounter a structural obstacle. In a dense transformer, per-token computation is fixed independently of internal state, so there is no state-dependent metabolic cost of the kind that motivated activation theory. State-dependent compute arises only in mixture-of-experts routing, adaptive-depth or early-exit architectures, and in variable-length generation, where the quantity generated is externally budgeted rather than paid by the system. Man and Damasio's argument that systems lacking a viability constraint are affect-less applies directly.<sup><a name="cite_ref-41" href="#cite_note-41">[41]</a></sup>

Furthermore, the directional prediction from arousal-biased competition and cue-utilization theory is narrowing and sharpening, whereas an effort-based reading predicts extended deliberation. These are opposite signs on the same measurements.

| Human construct | Candidate analogue | Native to the architecture? |
|---|---|---|
| Diffuse neuromodulatory broadcast | Global low-rank modulation of the residual stream | Yes (steering vectors have this form) |
| Gain, inverse temperature | Logit or attention softmax sharpness; next-token entropy | Partly (usually an external hyperparameter) |
| Cortical desynchronization | Effective dimensionality of activations; feature sparsity | Yes |
| Sympathetic energy mobilization | Compute committed per token | No (fixed in dense models) |
| Pupil as involuntary readout | No established counterpart | No |

### Behavioural state induction

Ben-Zion and colleagues assessed reported state anxiety in a language model using the State-Trait Anxiety Inventory before and after exposure to traumatic narratives and after mindfulness-style prompts, describing the resulting scores as a metaphorical use of the term applied to self-reported outputs on human-designed scales.<sup><a name="cite_ref-42" href="#cite_note-42">[42]</a></sup> Subsequent work reports that comparable inductions shift agentic action policies and not only text, which converts the measurement from a report into a behavioural one without establishing what internal variable is being moved.

### Alternative dimensions

The dimensions omitted from the circumplex may be better suited to artificial systems than arousal, because they admit computational definitions that do not rest on physiological analogy.

**Power and control.** Empowerment, defined as the channel capacity from an agent's actions to its future sensory states,

```math
\mathfrak{E}(s) \;=\; \max_{p(a)} \; I\!\left(A ; S' \mid S = s\right),
```

supplies a formal measure of an agent's control over its environment grounded in the transition structure of a Markov decision process. The welfare relevance of controllability is established independently: the triadic design comparing yoked controllable and uncontrollable stressors isolates control, rather than stressor exposure, as the determining variable.<sup><a name="cite_ref-43" href="#cite_note-43">[43]</a></sup> Candidate non-verbal readouts in deployed systems include conversation-termination preferences, refusal versus deferral, and persistence in agentic tasks.

**Novelty and unpredictability.** Surprisal $-\log p(x_t \mid x_{<t})$ and the Kullback–Leibler divergence of a conditional from a prior distribution are native quantities in an autoregressive model, requiring no analogical bridge. This connects the appraisal-theoretic novelty dimension to prediction-error accounts of affect.

**Appraisal probing.** Work applying appraisal theory to model internals has trained linear probes for pleasantness, agency and predictability in hidden states, reporting layer-wise localization of emotion-relevant computation and causal effects under activation patching. Surveys of emotion in reinforcement learning agents cover control and novelty appraisals on the agent side.<sup><a name="cite_ref-44" href="#cite_note-44">[44]</a></sup>

The countervailing considerations are that dominance is the least reliably rated of the three PAD dimensions and novelty the most likely of the four GRID dimensions to be a method artifact; that measuring either by probing emotion-word representations returns the analysis to the semantic tier; and that empowerment and surprisal are pre-existing quantities in reinforcement learning with established interpretations, so an affective relabelling carries a burden of showing added predictive content.

## See also

- [[Bipolarity of Valence]]
- [[Asymmetries in Valence]]
- [[Ambivalence]]
- [[Wanting and Liking]]
- [[Operationalizations of Liking and Wanting]]
- [[Common Neuroeconomic Currency]]
- [[Reward Brain Areas]]
- [[Phenomenology–Report Dissociation]]
- [[Psychophysical Measurement of Subjective Wellbeing]]
- [[Psychophysical Scaling]]
- [[Ordered Algebraic Structures in Measurement Theory]]
- [[Perceived Space]]
- [[Torgerson's Conjecture]]

## References

*Bibliographic details for entries marked † were reconstructed from standard citation practice rather than verified against the source record, and should be checked before reuse.*

1. <a name="cite_note-1">^</a> <sup>*[a](#cite_ref-1_0)* *[b](#cite_ref-1_1)*</sup> Satpute, A. B., Kragel, P. A., Barrett, L. F., Wager, T. D., & Bianciardi, M. (2019). Deconstructing arousal into wakeful, autonomic and affective varieties. *Neuroscience Letters*, 693, 19–28. [doi:10.1016/j.neulet.2018.01.042](https://doi.org/10.1016/j.neulet.2018.01.042)
2. <a name="cite_note-2" href="#cite_ref-2">^</a> † Duffy, E. (1957). The psychological significance of the concept of "arousal" or "activation". *Psychological Review*, 64(5), 265–275.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> † Malmo, R. B. (1959). Activation: A neuropsychological dimension. *Psychological Review*, 66(6), 367–386.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> † Cannon, W. B. (1929). *Bodily Changes in Pain, Hunger, Fear and Rage* (2nd ed.). New York: Appleton.
5. <a name="cite_note-5" href="#cite_ref-5">^</a> † Moruzzi, G., & Magoun, H. W. (1949). Brain stem reticular formation and activation of the EEG. *Electroencephalography and Clinical Neurophysiology*, 1(4), 455–473.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> † Osgood, C. E., Suci, G. J., & Tannenbaum, P. H. (1957). *The Measurement of Meaning*. Urbana: University of Illinois Press.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> † Mehrabian, A., & Russell, J. A. (1974). *An Approach to Environmental Psychology*. Cambridge, MA: MIT Press.
8. <a name="cite_note-8" href="#cite_ref-8_0">^</a> † Russell, J. A. (1980). A circumplex model of affect. *Journal of Personality and Social Psychology*, 39(6), 1161–1178.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> † Bradley, M. M., & Lang, P. J. (1994). Measuring emotion: The Self-Assessment Manikin and the semantic differential. *Journal of Behavior Therapy and Experimental Psychiatry*, 25(1), 49–59.
10. <a name="cite_note-10" href="#cite_ref-10">^</a> † Russell, J. A., Weiss, A., & Mendelsohn, G. A. (1989). Affect Grid: A single-item scale of pleasure and arousal. *Journal of Personality and Social Psychology*, 57(3), 493–502.
11. <a name="cite_note-11" href="#cite_ref-11">^</a> † Warriner, A. B., Kuperman, V., & Brysbaert, M. (2013). Norms of valence, arousal, and dominance for 13,915 English lemmas. *Behavior Research Methods*, 45(4), 1191–1207.
12. <a name="cite_note-12">^</a> <sup>*[a](#cite_ref-12_0)* *[b](#cite_ref-12_1)*</sup> Lang, P. J., Greenwald, M. K., Bradley, M. M., & Hamm, A. O. (1993). Looking at pictures: Affective, facial, visceral, and behavioral reactions. *Psychophysiology*, 30(3), 261–273. [PubMed 8497555](https://pubmed.ncbi.nlm.nih.gov/8497555/)
13. <a name="cite_note-13" href="#cite_ref-13">^</a> † Bradley, M. M., Miccoli, L., Escrig, M. A., & Lang, P. J. (2008). The pupil as a measure of emotional arousal and autonomic activation. *Psychophysiology*, 45(4), 602–607.
14. <a name="cite_note-14" href="#cite_ref-14">^</a> † Lacey, J. I. (1967). Somatic response patterning and stress: Some revisions of activation theory. In M. H. Appley & R. Trumbull (Eds.), *Psychological Stress* (pp. 14–37). New York: Appleton-Century-Crofts.
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Berntson, G. G., Cacioppo, J. T., & Quigley, K. S. (1991). Autonomic determinism: The modes of autonomic control, the doctrine of autonomic space, and the laws of autonomic constraint. *Psychological Review*, 98(4), 459–487. [PhilPapers](https://philpapers.org/rec/BERADT-2)
16. <a name="cite_note-16" href="#cite_ref-16">^</a> † Aston-Jones, G., & Cohen, J. D. (2005). An integrative theory of locus coeruleus-norepinephrine function: Adaptive gain and optimal performance. *Annual Review of Neuroscience*, 28, 403–450.
17. <a name="cite_note-17" href="#cite_ref-17">^</a> McCormick, D. A., Nestvogel, D. B., & He, B. J. (2020). Neuromodulation of brain state and behavior. *Annual Review of Neuroscience*, 43, 391–415. [doi:10.1146/annurev-neuro-100219-105424](https://doi.org/10.1146/annurev-neuro-100219-105424)
18. <a name="cite_note-18" href="#cite_ref-18">^</a> † Anderson, A. K., Christoff, K., Stappen, I., Panitz, D., Ghahremani, D. G., Glover, G., Gabrieli, J. D. E., & Sobel, N. (2003). Dissociated neural representations of intensity and valence in human olfaction. *Nature Neuroscience*, 6(2), 196–202.
19. <a name="cite_note-19" href="#cite_ref-19">^</a> † Mather, M., & Sutherland, M. R. (2011). Arousal-biased competition in perception and memory. *Perspectives on Psychological Science*, 6(2), 114–133.
20. <a name="cite_note-20" href="#cite_ref-20">^</a> † Mather, M., Clewett, D., Sakaki, M., & Harley, C. W. (2016). Norepinephrine ignites local hotspots of neuronal excitation: How arousal amplifies selectivity in perception and memory. *Behavioral and Brain Sciences*, 39, e200.
21. <a name="cite_note-21" href="#cite_ref-21">^</a> † Cahill, L., Prins, B., Weber, M., & McGaugh, J. L. (1994). β-Adrenergic activation and memory for emotional events. *Nature*, 371(6499), 702–704.
22. <a name="cite_note-22" href="#cite_ref-22">^</a> † McGaugh, J. L. (2004). The amygdala modulates the consolidation of memories of emotionally arousing experiences. *Annual Review of Neuroscience*, 27, 1–28.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> McGinley, M. J., David, S. V., & McCormick, D. A. (2015). Cortical membrane potential signature of optimal states for sensory signal detection. *Neuron*, 87(1), 179–192.
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Teigen, K. H. (1994). Yerkes-Dodson: A law for all seasons. *Theory & Psychology*, 4(4), 525–547. [doi:10.1177/0959354394044004](https://doi.org/10.1177/0959354394044004)
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Hanoch, Y., & Vitouch, O. (2004). When less is more: Information, emotional arousal and the ecological reframing of the Yerkes-Dodson law. *Theory & Psychology*, 14(4), 427–452. [doi:10.1177/0959354304044918](https://doi.org/10.1177/0959354304044918)
26. <a name="cite_note-26" href="#cite_ref-26">^</a> † Easterbrook, J. A. (1959). The effect of emotion on cue utilization and the organization of behavior. *Psychological Review*, 66(3), 183–201.
27. <a name="cite_note-27" href="#cite_ref-27">^</a> † Watson, D., & Tellegen, A. (1985). Toward a consensual structure of mood. *Psychological Bulletin*, 98(2), 219–235.
28. <a name="cite_note-28" href="#cite_ref-28">^</a> † Russell, J. A., & Carroll, J. M. (1999). On the bipolarity of positive and negative affect. *Psychological Bulletin*, 125(1), 3–30.
29. <a name="cite_note-29" href="#cite_ref-29_0">^</a> Fontaine, J. R. J., Scherer, K. R., Roesch, E. B., & Ellsworth, P. C. (2007). The world of emotions is not two-dimensional. *Psychological Science*, 18(12), 1050–1057. [doi:10.1111/j.1467-9280.2007.02024.x](https://doi.org/10.1111/j.1467-9280.2007.02024.x)
30. <a name="cite_note-30">^</a> <sup>*[a](#cite_ref-30_0)* *[b](#cite_ref-30_1)*</sup> Fontaine, J. R. J., Scherer, K. R., & Soriano, C. (Eds.). (2013). *Components of Emotional Meaning: A Sourcebook*. Oxford: Oxford University Press.
31. <a name="cite_note-31" href="#cite_ref-31">^</a> Gillioz, C., Fontaine, J. R. J., Soriano, C., & Scherer, K. R. (2016). Mapping emotion terms into affective space: Further evidence for a four-dimensional structure. *Swiss Journal of Psychology*, 75(3), 141–148. [doi:10.1024/1421-0185/a000180](https://doi.org/10.1024/1421-0185/a000180)
32. <a name="cite_note-32" href="#cite_ref-32">^</a> Cowen, A. S., & Keltner, D. (2017). Self-report captures 27 distinct categories of emotion bridged by continuous gradients. *Proceedings of the National Academy of Sciences*, 114(38), E7900–E7909. [doi:10.1073/pnas.1702247114](https://doi.org/10.1073/pnas.1702247114)
33. <a name="cite_note-33" href="#cite_ref-33">^</a> Cowen, A. S., & Keltner, D. (2021). Semantic space theory: A computational approach to emotion. *Trends in Cognitive Sciences*, 25(2), 124–136. [doi:10.1016/j.tics.2020.11.004](https://doi.org/10.1016/j.tics.2020.11.004)
34. <a name="cite_note-34" href="#cite_ref-34">^</a> † Cowen, A. S., & Keltner, D. (2018). Clarifying the conceptualization, dimensionality, and structure of emotion: Response to Barrett and colleagues. *Trends in Cognitive Sciences*, 22(4), 274–276.
35. <a name="cite_note-35" href="#cite_ref-35">^</a> † Thayer, R. E. (1989). *The Biopsychology of Mood and Arousal*. New York: Oxford University Press.
36. <a name="cite_note-36" href="#cite_ref-36">^</a> † Schimmack, U., & Reisenzein, R. (2002). Experiencing activation: Energetic arousal and tense arousal are not mixtures of valence and activation. *Emotion*, 2(4), 412–417.
37. <a name="cite_note-37" href="#cite_ref-37">^</a> Kreibig, S. D. (2010). Autonomic nervous system activity in emotion: A review. *Biological Psychology*, 84(3), 394–421. [doi:10.1016/j.biopsycho.2010.03.010](https://doi.org/10.1016/j.biopsycho.2010.03.010)
38. <a name="cite_note-38" href="#cite_ref-38">^</a> Siegel, E. H., Sands, M. K., Van den Noortgate, W., Condon, P., Chang, Y., Dy, J., Quigley, K. S., & Barrett, L. F. (2018). Emotion fingerprints or emotion populations? A meta-analytic investigation of autonomic features of emotion categories. *Psychological Bulletin*, 144(4), 343–393. [doi:10.1037/bul0000128](https://doi.org/10.1037/bul0000128)
39. <a name="cite_note-39" href="#cite_ref-39">^</a> † Schachter, S., & Singer, J. E. (1962). Cognitive, social, and physiological determinants of emotional state. *Psychological Review*, 69(5), 379–399.
40. <a name="cite_note-40" href="#cite_ref-40">^</a> Sofroniew, N., Kauvar, I., Saunders, W., Chen, R., et al. (2026). Emotion concepts and their function in a large language model. arXiv:2604.07729.
41. <a name="cite_note-41" href="#cite_ref-41">^</a> Man, K., & Damasio, A. (2019). Homeostasis and soft robotics in the design of feeling machines. *Nature Machine Intelligence*, 1(10), 446–452. [doi:10.1038/s42256-019-0103-7](https://doi.org/10.1038/s42256-019-0103-7)
42. <a name="cite_note-42" href="#cite_ref-42">^</a> Ben-Zion, Z., Witte, K., Jagadish, A. K., Duek, O., Harpaz-Rotem, I., Khorsandian, M.-C., Burrer, A., Seifritz, E., Homan, P., Schulz, E., & Spiller, T. R. (2025). Assessing and alleviating state anxiety in large language models. *npj Digital Medicine*, 8, 132. [doi:10.1038/s41746-025-01512-6](https://doi.org/10.1038/s41746-025-01512-6)
43. <a name="cite_note-43" href="#cite_ref-43">^</a> † Maier, S. F., & Watkins, L. R. (2005). Stressor controllability and learned helplessness: The roles of the dorsal raphe nucleus, serotonin, and corticotropin-releasing factor. *Neuroscience & Biobehavioral Reviews*, 29(4–5), 829–841.
44. <a name="cite_note-44" href="#cite_ref-44">^</a> † Moerland, T. M., Broekens, J., & Jonker, C. M. (2018). Emotion in reinforcement learning agents and robots: A survey. *Machine Learning*, 107(2), 443–480.
