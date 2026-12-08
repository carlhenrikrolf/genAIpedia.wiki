The **temporal dynamics of hedonic tone** concern how the pleasantness or unpleasantness of experience — its *valence* — rises, falls and reverses over time. This article treats hedonic tone as a signal $v(t)$ defined over time and surveys what neuroscience and psychology have established about its behaviour at short timescales, primarily below one second and secondarily up to about one minute. Longer phenomena, such as the persistence of a mood across hours or the retrospective evaluation of an episode lasting many minutes, are discussed only as contrast. Two recurring questions organise the field: whether valence is a single bipolar quantity or a pair of partly independent positive and negative quantities, and whether the *rate of change* of hedonic tone is itself represented and perceived, which in turn requires that recently elapsed values be briefly retained.

## Scope and conceptual preliminaries

### Valence as one dimension or two

Whether $v(t)$ is a scalar or a vector is contested, and the choice determines what a "change in hedonic tone" even means. The circumplex model treats pleasure–displeasure as one bipolar axis crossed with arousal,<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> and most continuous-rating instruments inherit this assumption. The competing tradition associated with the Positive and Negative Affect Schedule treats positive affect (PA) and negative affect (NA) as separable,<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> and the Evaluative Space Model holds that the two have distinct activation functions and can be co-activated, producing [[Ambivalence|ambivalence]], or co-inhibited into indifference.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> A defence of bipolarity argued that much apparent independence is an artefact of measurement error and response format.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> The debate remains open; dense within-person sampling continues to reveal moments at which PA and NA are jointly elevated. The practical consequence is that a hedonic trajectory is sometimes a scalar path $v(t)$ and sometimes a planar path $`(\,\mathrm{PA}(t),\ \mathrm{NA}(t)\,)`$, in which "becoming less negative" and "becoming more positive" are distinct motions. The dimensional question is treated at length in [[Bipolarity of Valence]] and [[Asymmetries in Valence]].

### Perceiving change and the specious present

Detecting that hedonic tone is changing presupposes that the just-elapsed value remains available for comparison with the present value. Formally, an estimate of the instantaneous rate of change,

```math
\dot v(t)\;\approx\;\frac{v(t)-v(t-\Delta)}{\Delta},
```

cannot be formed unless $v(t-\Delta)$ is held in some buffer over the interval $\Delta$. This is the classical problem of the *specious present* — the proposition that the experienced "now" has a small but non-zero temporal width — discussed by William James and given a tripartite analysis (retention of the just-past, primal impression of the now, protention of the about-to-come) by Edmund Husserl ([Wikipedia](https://en.wikipedia.org/wiki/Specious_present); [SEP](https://plato.stanford.edu/entries/consciousness-temporal/)). On this analysis a perceived first derivative of hedonic tone corresponds to a protention, while the lingering of the just-past value corresponds to a retention or to short-term memory; the empirical status of such an affective buffer is examined below. Estimates of the width of the specious present range from a few hundred milliseconds to a few seconds depending on operationalisation, and no single value is agreed. Whether the nervous system represents $\dot v(t)$ as a quantity in its own right — as opposed to merely registering successive levels — is not settled, and the question is the affective counterpart of long-standing debates about motion perception.

## Continuous real-time measurement of valence

### Instruments

The systematic measurement of moment-to-moment valence began with the **affect rating dial** introduced for the study of marital interaction, a potentiometer that participants rotated to indicate feeling on a continuum from very negative to very positive while watching a recording of their own conversation.<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup> Later instruments preserved the same logic while moving to two-dimensional spaces and digital sampling.

| Instrument | Source | Format | Dimensions |
|---|---|---|---|
| Affect rating dial | Levenson & Gottman<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup> | Knob (potentiometer) | Valence (bipolar) |
| FeelTrace | Cowie et al.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> | Mouse cursor in a disc | Valence × activation |
| Two-Dimensional Emotion Space (2DES) | Schubert<sup><a name="cite_ref-7_0" href="#cite_note-7">[7]</a></sup> | Mouse in a plane | Valence × arousal |
| EMuJoy | Nagel et al.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup> | Joystick | Valence × arousal |
| CARMA / DARMA | Girard; Girard & Wright<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> | Mouse / gamepad | One or two axes |
| CASE (JERI interface) | Sharma et al.<sup><a name="cite_ref-10_0" href="#cite_note-10">[10]</a></sup> | Joystick, 20 Hz | Valence × arousal |

Because all of these route an inner feeling through a hand movement, they share the methodological problem discussed under [[Phenomenology–Report Dissociation]]: the recorded trace is a *report* of hedonic tone, lagged and smoothed relative to whatever is reported.

### Empirical findings from continuous traces

Several regularities recur across studies. Continuous valence traces are smooth and strongly autocorrelated, so that time-series modelling typically requires first-order differencing to remove trends and an autoregressive term to absorb serial dependence; a model of this kind accounted for roughly a third to three-quarters of the variance in valence and arousal across four pieces of Romantic music.<sup><a name="cite_ref-7_1" href="#cite_note-7">[7]</a></sup> In that work, changes in loudness and tempo were the dominant drivers of arousal, with valence more weakly and variably predicted by melodic and harmonic features. The latency of valence updates is itself measurable: a test–retest study of continuous ratings of music reported that listeners took on the order of several seconds to register a change in valence after a musical event, with arousal updating more slowly still, while overall reliability remained acceptable across dimensions.<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup>

The reaction lag intrinsic to continuous annotation has been estimated directly. Analyses that align annotation traces against the stimuli that evoked them put the delay in the range of roughly one to six seconds, varying with annotator, with the dimension being rated, and with the stimulus.<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> Inter-rater agreement on continuous valence is moderate and improves once such temporal offsets are corrected, which is why discretising the plane into quadrants often yields the most stable summary.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> In the marital-interaction paradigm, dial traces nonetheless carried real predictive weight: the moment-to-moment affect recorded during a conflict discussion discriminated interaction types and was associated with change in marital satisfaction measured years later.<sup><a name="cite_ref-5_2" href="#cite_note-5">[5]</a></sup> Open datasets in the affective-computing tradition report that joystick valence–arousal trajectories separate amusing, boring, relaxing and frightening videos and covary with electrodermal and cardiac signals.<sup><a name="cite_ref-10_1" href="#cite_note-10">[10]</a></sup>

### Effective temporal resolution

Combining the perceptual–motor lag of one to six seconds with the appraisal latencies discussed below, the effective resolution of continuous self-report for hedonic tone is on the order of one to three seconds. Below that floor the instruments do not resolve genuine dynamics but smear them, so claims about sub-second valence change must rest on physiological or behavioural proxies — startle modulation, facial electromyography, pupillometry, electroencephalography, the haemodynamic response — or on reaction-time designs such as affective priming, rather than on dials and joysticks.

## Opponent-process theory and its developments

### The original theory

Opponent-process theory proposes that any affect-eliciting stimulus sets in motion two opposed processes: a fast **a-process** that tracks the stimulus closely and a slower **b-process** of opposite hedonic sign that is sluggish to rise and sluggish to decay.<sup><a name="cite_ref-14_0" href="#cite_note-14">[14]</a></sup> The manifest affect is their algebraic sum,

$$A(t) = a(t) - b(t),$$

which generates a stereotyped trajectory: a peak at stimulus onset before the b-process has grown, an adapted steady state in which the two partly cancel, and an offset rebound of opposite sign once the stimulus ends and only the slow b-process remains. With repetition the b-process is held to strengthen and lengthen while the a-process weakens, so that the affective balance shifts over successive encounters.<sup><a name="cite_ref-15_0" href="#cite_note-15">[15]</a></sup> The textbook illustration contrasts the novice parachutist, dominated by pre-jump fear and post-landing relief, with the veteran, dominated by in-air thrill and prolonged post-jump exhilaration; an analogous account is given of the transition from drug euphoria to withdrawal craving.<sup><a name="cite_ref-15_1" href="#cite_note-15">[15]</a></sup>

### Allostatic extension

An influential refinement reframes the b-process in the language of allostasis: under chronic stimulation the system does not return to its original set point between bouts but stabilises at a progressively lower hedonic baseline, so that withdrawal states become durable rather than transient.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> This account ties the slow opponent component to recruitment of stress neurotransmission in the extended amygdala and has become the dominant neurobiological reading of opponent dynamics in addiction.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup> The relevant circuitry is surveyed in [[Reward Brain Areas]].

### Incentive-sensitization as an alternative

A separate research programme argues that the central driver of addiction is not the negative b-process but a sensitised "wanting" system that can persist long after withdrawal has resolved and that is dissociable from hedonic "liking."<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup> On this view, distress during withdrawal is neither necessary nor sufficient for compulsive pursuit, and pleasure can decline or remain flat even as wanting grows — predictions that diverge from a strict opponent-process reading.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> Because this account separates the *level* of liking from the *motivational pull* that tends to track changes and cues, it bears directly on whether wanting behaves like a derivative-sensitive signal; the distinction is developed in [[Wanting and Liking]] and [[Operationalizations of Liking and Wanting]].

### Dual-process habituation and sensitization

A related but independent framework attributes response change over repeated stimulation to two summed central processes, a decremental habituation and an incremental sensitization.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> Developed for reflex and startle data on the seconds-to-minutes timescale, it shares the dual-antagonist architecture of opponent-process theory but does not specifically concern valence. Later work found that dishabituation does not reduce cleanly to sensitization, challenging one of its specific predictions.<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup>

### Critiques

Laboratory tests of opponent-process predictions in induced affect have yielded only partial support: predicted offset rebounds have not appeared reliably, and the postulated inverse relation between the sizes of the a- and b-components has not been consistently observed.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup> Critics further note that many phenomena the theory explains can be redescribed by simpler mechanisms — habituation with recovery, predictive-coding offset responses, or allostatic set-point drift — and that the model is largely silent about sub-second dynamics and about the dimensional structure of affect. The framework is therefore best regarded as a partial description that has been substantially absorbed into the allostatic account on one side and qualified by the incentive-sensitization account on the other.

## Valence in short-term and sensory memory

A recurring question is whether there exists an affective analogue of the brief perceptual stores — iconic memory of roughly a quarter second for vision, echoic memory of a few seconds for audition — that would hold the hedonic value of a just-departed stimulus while the percept itself fades. Such a store is what an estimate of $\dot v(t)$ would require.

### Absence of a named construct

No published construct exists under names such as "affective iconic memory," "affective echoic memory," or "hedonic sensory store." The classical sensory-memory literature is organised around perceptual content rather than affective value, so the question has not been posed in those terms. This appears to be a genuine gap rather than a settled negative result; the findings below are the closest adjacent evidence and are better read as constraints on, than confirmations of, such a store.

### Affective priming time course

The behavioural measure that comes closest to the sub-second range is affective (evaluative) priming, in which a valenced prime speeds or slows evaluation of a subsequent target. Varying the stimulus-onset asynchrony (SOA) between prime and target maps the time course of the automatically evoked valence: reliable priming was obtained at very short asynchronies around zero to 150 milliseconds and was attenuated or absent by 300 to 450 milliseconds when prime and target occupied different locations, with a centrally presented prime extending the effect somewhat.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> The pattern indicates that an automatically activated hedonic value has a rapid onset and a short life, decaying substantially within roughly a second; a later study replicated priming at a 300-millisecond but not a 1000-millisecond asynchrony for newly acquired valences.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup> This is an influence on the processing of a new stimulus rather than a direct readout of a held value, so it bounds, without demonstrating, an affective sensory store.

### Affective working memory

More direct evidence that a hedonic value can be maintained without its eliciting stimulus comes from a delayed-comparison paradigm in which participants hold their emotional reaction to a target image across a multi-second delay and then judge whether a probe feels more or less intense.<sup><a name="cite_ref-25_0" href="#cite_note-25">[25]</a></sup> A double dissociation was reported: a concurrent emotion-regulation demand selectively degraded maintenance of affective intensity while sparing maintenance of a perceptual feature, whereas concurrent verbal or visuospatial load disrupted the perceptual feature while leaving — or even improving — affective maintenance, and the effects depended on the presence of a delay.<sup><a name="cite_ref-25_1" href="#cite_note-25">[25]</a></sup> This work has been consolidated into a proposed *affective working memory* with antecedents in the notion of affective chronometry, the description of an emotional response in terms of its rise time, peak, and recovery.<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> The relevant timescale here is seconds to tens of seconds — a working-memory rather than a sensory-store window.

### Neural persistence of valenced responses

Neuroimaging and psychophysiology indicate that the neural correlates of a brief valenced event outlast the event itself. Amygdala activity evoked by emotional pictures returns toward baseline within roughly ten to fifteen seconds in healthy individuals but persists markedly longer in depression,<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> and individual differences in this amygdala persistence predict higher day-to-day negative affect and lower well-being.<sup><a name="cite_ref-28" href="#cite_note-28">[28]</a></sup> Such persistence — on the order of tens of seconds — sits well above the sensory-store window and overlaps the affective-working-memory range.

### Startle modulation and the emotional attentional blink

Two probe-based measures resolve faster dynamics. The acoustic startle reflex elicited during picture viewing is potentiated by unpleasant and attenuated by pleasant pictures, with the modulation expressed within a few hundred milliseconds and tracking valence picture by picture, which shows that an affective state is behaviourally available almost immediately and is sustained through the viewing interval.<sup><a name="cite_ref-29" href="#cite_note-29">[29]</a></sup> In rapid serial visual presentation, a task-irrelevant emotional item impairs detection of a following target — an emotion-induced analogue of the attentional blink, whose canonical duration is roughly 200 to 500 milliseconds.<sup><a name="cite_ref-30" href="#cite_note-30">[30]</a></sup> These paradigms demonstrate that affective stimuli bias processing within hundreds of milliseconds, but they index attentional capture and reflex modulation rather than the storage of a hedonic value as such.

### Sensory-specific satiety

Feeding studies supply a further, often overlooked source of evidence. The rated pleasantness of a food falls within about two minutes of eating it and recovers only partly over the following hour, and the decline is specific to the eaten food relative to comparable uneaten foods, implying that the brain retains a recently sampled flavour's hedonic value long enough to steer subsequent selection.<sup><a name="cite_ref-31_0" href="#cite_note-31">[31]</a></sup> This is a working-memory-to-minutes phenomenon rather than a sensory-store one, but it confirms short-term retention of a specifically hedonic quantity. Related psychophysical issues are discussed in [[Psychophysics of Pain]] and [[Psychophysical Scaling]].

### Open questions

Three gaps follow from the above. First, no paradigm probes a sub-second affective store directly: priming establishes that a primed valence influences processing for a few hundred milliseconds but not that a value can be read back out. Second, the interval between roughly 300 milliseconds and a few seconds is essentially uncharted for the direct retention of valence, falling between the priming and working-memory literatures. Third, almost all of this work uses one-dimensional valence and so cannot detect compound motions in the $(\mathrm{PA},\mathrm{NA})$ plane, such as a simultaneous fall in positive and rise in negative affect. A delayed-comparison or change-detection task using delays from about 100 milliseconds to a few seconds, with independent positive and negative probes, would address the existence of an affective sensory store and the dimensional question at once.

## Phasic valence trajectories

A family of models depicts hedonic tone as tracing a characteristic curve over a single behavioural episode. The diagrams below are schematic illustrations of the shapes these models describe, not plots of specific datasets.

### The pleasure cycle

The **pleasure cycle** describes reward-related affect as passing through an *appetitive* phase of rising anticipation in which wanting predominates, a *consummatory* phase of peak pleasure in which liking predominates, and a *satiety* or post-consummatory phase of decline.<sup><a name="cite_ref-32_0" href="#cite_note-32">[32]</a></sup> The framework draws on the older ethological distinction between appetitive and consummatory behaviour<sup><a name="cite_ref-33" href="#cite_note-33">[33]</a></sup> and locates the descending phase in mechanisms of satiety and alliesthesia.<sup><a name="cite_ref-34_0" href="#cite_note-34">[34]</a></sup> Plotted against time, the curve has a positive derivative through the appetitive build-up, a maximum at consummation, and a negative derivative through satiety, sometimes dipping below neutral in the refractory phase.<sup><a name="cite_ref-35_0" href="#cite_note-35">[35]</a></sup>

```mermaid
xychart-beta
    title "Pleasure cycle (schematic)"
    x-axis "Time (schematic): appetitive -> consummatory -> satiety" [0, 10, 20, 30, 40, 50, 60, 70, 80]
    y-axis "Hedonic tone" -2 --> 10
    line [0, 2, 5, 8, 9, 7, 4, 1, -1]
```

### Sexual response cycle

The four-phase model of the human sexual response — excitement, plateau, orgasm, resolution, with a refractory period — is a structurally identical trajectory at the timescale of minutes and is sometimes used as a canonical instance of the pleasure cycle ([Britannica](https://www.britannica.com/topic/sexual-response-cycle)).<sup><a name="cite_ref-36" href="#cite_note-36">[36]</a></sup> Excitement and plateau correspond to the appetitive and early consummatory phases, orgasm to the consummatory peak, and resolution to satiety. Later models dispute the linearity and the universality of the phase order, proposing circular or desire-led alternatives, but retain the phasic format.

```mermaid
xychart-beta
    title "Sexual response cycle (schematic, after Masters & Johnson)"
    x-axis "Time (schematic)" [0, 5, 10, 12, 13, 15, 20]
    y-axis "Arousal / pleasure" 0 --> 10
    line [0, 4, 7, 9, 10, 5, 2]
```

### Sensory-specific satiety curve

The decline of food pleasantness over consumption is the satiety arm of the pleasure cycle rendered as an explicit decay curve, steepest in the first minutes and recovering partially thereafter.<sup><a name="cite_ref-31_1" href="#cite_note-31">[31]</a></sup>

```mermaid
xychart-beta
    title "Sensory-specific satiety (schematic)"
    x-axis "Time after consumption (min)" [0, 2, 20, 40, 60]
    y-axis "Pleasantness of eaten food" 0 --> 10
    line [9, 5, 4, 5, 6]
```

### Opponent-process trace

The opponent-process model predicts a distinct shape over a single stimulation: an onset peak, an adapted plateau, and an offset rebound of opposite sign,<sup><a name="cite_ref-14_1" href="#cite_note-14">[14]</a></sup> the manifest affect being $A(t)=a(t)-b(t)$.

```mermaid
xychart-beta
    title "Opponent-process affect (schematic)"
    x-axis "Time (a.u.): stimulus on 1-7, off after 7" [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    y-axis "Manifest affect A = a - b" -4 --> 8
    line [0, 7, 5, 4, 4, 4, 4, 0, -3, -2, -1]
```

### Alliesthesia and the Wundt–Berlyne curve

Two further constructs supply the machinery behind the descending phase rather than a temporal trajectory of their own. *Alliesthesia* is the finding that the same stimulus is rated pleasant or unpleasant according to the internal state of the subject, so that a sweet taste pleasant when hungry becomes aversive when sated.<sup><a name="cite_ref-34_1" href="#cite_note-34">[34]</a></sup> The Wundt curve, developed in the psychobiology of aesthetics, plots hedonic value as an inverted-U over stimulus intensity, novelty or complexity rather than over time,<sup><a name="cite_ref-37" href="#cite_note-37">[37]</a></sup> and is invoked to explain why a stimulus pleasant at moderate intensity becomes aversive at high intensity. Both are complements to, rather than instances of, the temporal pleasure cycle.

## Remembered utility

At the upper edge of the relevant timescale, and arguably beyond it, lies the question of how a moment-to-moment hedonic trace is summarised in memory. Retrospective evaluations of pleasant and aversive episodes are well predicted by the average of the most intense moment and the final moment — the *peak-end rule* — while the duration of the episode contributes almost nothing, a pattern termed *duration neglect* ([Wikipedia](https://en.wikipedia.org/wiki/Peak%E2%80%93end_rule)).<sup><a name="cite_ref-38" href="#cite_note-38">[38]</a></sup> In a colonoscopy study the correlation between objective duration and remembered unpleasantness was negligible,<sup><a name="cite_ref-39" href="#cite_note-39">[39]</a></sup> and in cold-pressor experiments people preferred to repeat a longer exposure with a gentler ending over a shorter but uniformly cold one, accepting more total discomfort for a better-remembered end.<sup><a name="cite_ref-40" href="#cite_note-40">[40]</a></sup> The conceptual distinction between this *remembered* utility and the *experienced* utility sampled in real time clarifies that the bulk of the derivative information in a hedonic trajectory is discarded in retrospect.<sup><a name="cite_ref-41" href="#cite_note-41">[41]</a></sup> These phenomena concern episodes of minutes to hours and are noted here only for contrast.

## Affective inertia and momentum

A small literature models the rate of change of affect explicitly. *Emotional inertia* is operationalised as the lag-one autocorrelation of an affect time series, the coefficient $\phi$ in the autoregressive model

```math
x_t = c + \phi\,x_{t-1} + \varepsilon_t,
```

where a larger $\phi$ means the present state is more predictable from the immediately preceding one and the affect changes more sluggishly.<sup><a name="cite_ref-42" href="#cite_note-42">[42]</a></sup> Higher inertia is associated with depressive symptoms and prospectively predicts the onset of depression in adolescence.<sup><a name="cite_ref-43" href="#cite_note-43">[43]</a></sup> Notions of affective velocity, momentum or acceleration are occasionally invoked but are seldom operationalised beyond this first-order autoregressive form, so the existence of a represented second derivative of hedonic tone remains speculative. These measures operate at the timescale of experience sampling — minutes to hours between observations — rather than the sub-second range, but they establish the practice of treating affect as a stochastic dynamical process. As a longer-timescale contrast, recalled emotion durations range from under half an hour for surprise, fear, disgust and shame to many hours for sadness.<sup><a name="cite_ref-44" href="#cite_note-44">[44]</a></sup>

## Summary

Continuous self-report resolves hedonic change at a floor of about one to three seconds, set by a reaction lag of one to six seconds and high serial correlation in the traces; sub-second dynamics must be inferred from physiological and reaction-time proxies. Opponent-process theory remains a useful description of onset peaks and offset rebounds but has been qualified by allostatic and incentive-sensitization accounts and is only partly confirmed in the laboratory. A direct affective analogue of iconic or echoic memory has neither been named nor measured; affective priming bounds an automatic valence to a few hundred milliseconds, affective working memory demonstrates retention over several seconds, and amygdala persistence extends to tens of seconds, leaving the interval from about 300 milliseconds to a few seconds uncharted. The pleasure cycle and its structural relatives — the sexual response cycle, the sensory-specific-satiety curve, the opponent-process trace — render hedonic tone as a continuous phasic trajectory over a single episode, which is what makes its time derivative well defined; whether that derivative, or any higher derivative, is itself represented and perceived is an open question that the bipolarity of valence further complicates.

## See also

- [[Bipolarity of Valence]]
- [[Asymmetries in Valence]]
- [[Ambivalence]]
- [[Wanting and Liking]]
- [[Operationalizations of Liking and Wanting]]
- [[Reward Brain Areas]]
- [[Psychophysics of Pain]]
- [[Psychophysical Scaling]]
- [[Phenomenology–Report Dissociation]]

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Russell, J. A. (1980). A circumplex model of affect. *Journal of Personality and Social Psychology*, 39(6), 1161–1178.
2. <a name="cite_note-2" href="#cite_ref-2">^</a> Watson, D., & Tellegen, A. (1985). Toward a consensual structure of mood. *Psychological Bulletin*, 98(2), 219–235.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Cacioppo, J. T., Gardner, W. L., & Berntson, G. G. (1997). Beyond bipolar conceptualizations and measures: The case of attitudes and evaluative space. *Personality and Social Psychology Review*, 1(1), 3–25.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Russell, J. A., & Carroll, J. M. (1999). On the bipolarity of positive and negative affect. *Psychological Bulletin*, 125(1), 3–30.
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5_0)* *[b](#cite_ref-5_1)* *[c](#cite_ref-5_2)*</sup> Levenson, R. W., & Gottman, J. M. (1985). Physiological and affective predictors of change in relationship satisfaction. *Journal of Personality and Social Psychology*, 49(1), 85–94. (See also Levenson & Gottman, 1983, *Psychophysiology*, for the rating-dial method.)
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Cowie, R., Douglas-Cowie, E., Savvidou, S., McMahon, E., Sawey, M., & Schröder, M. (2000). 'FEELTRACE': An instrument for recording perceived emotion in real time. *Proceedings of the ISCA Workshop on Speech and Emotion*, 19–24.
7. <a name="cite_note-7">^</a> <sup>*[a](#cite_ref-7_0)* *[b](#cite_ref-7_1)*</sup> Schubert, E. (2004). Modeling perceived emotion with continuous musical features. *Music Perception*, 21(4), 561–585. (The 2DES is introduced in Schubert, 1999, *Australian Journal of Psychology*, 51, 154–165.)
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Nagel, F., Kopiez, R., Grewe, O., & Altenmüller, E. (2007). EMuJoy: Software for continuous measurement of perceived emotions in music. *Behavior Research Methods*, 39(2), 283–290.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Girard, J. M. (2014). CARMA: Software for continuous affect rating and media annotation. *Journal of Open Research Software*, 2(1), e5. Girard, J. M., & Wright, A. G. C. (2018). DARMA: Software for dual axis rating and media annotation. *Behavior Research Methods*, 50, 902–909.
10. <a name="cite_note-10">^</a> <sup>*[a](#cite_ref-10_0)* *[b](#cite_ref-10_1)*</sup> Sharma, K., Castellini, C., van den Broek, E. L., Albu-Schaeffer, A., & Schwenker, F. (2019). A dataset of continuous affect annotations and physiological signals for emotion analysis. *Scientific Data*, 6, 196.
11. <a name="cite_note-11" href="#cite_ref-11">^</a> Schubert, E. (2013). Reliability issues regarding the beginning, middle and end of continuous emotion ratings to music. *Musicae Scientiae*, 17(1), 84–102.
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Mariooryad, S., & Busso, C. (2015). Correcting time-continuous emotional labels by modeling the reaction lag of evaluators. *IEEE Transactions on Affective Computing*, 6(2), 97–108.
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Reidsma, D., Heylen, D., & Ordelman, R. (2006). Annotating emotion in meetings. *Proceedings of LREC 2006*. (On offset correction and quadrant agreement for continuous annotation.)
14. <a name="cite_note-14">^</a> <sup>*[a](#cite_ref-14_0)* *[b](#cite_ref-14_1)*</sup> Solomon, R. L., & Corbit, J. D. (1974). An opponent-process theory of motivation: I. Temporal dynamics of affect. *Psychological Review*, 81(2), 119–145.
15. <a name="cite_note-15">^</a> <sup>*[a](#cite_ref-15_0)* *[b](#cite_ref-15_1)*</sup> Solomon, R. L. (1980). The opponent-process theory of acquired motivation: The costs of pleasure and the benefits of pain. *American Psychologist*, 35(8), 691–712.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Koob, G. F., & Le Moal, M. (1997). Drug abuse: Hedonic homeostatic dysregulation. *Science*, 278(5335), 52–58.
17. <a name="cite_note-17" href="#cite_ref-17">^</a> Koob, G. F., & Le Moal, M. (2008). Addiction and the brain antireward system. *Annual Review of Psychology*, 59, 29–53. (See also Koob & Le Moal, 2001, *Neuropsychopharmacology*, 24, 97–129.)
18. <a name="cite_note-18" href="#cite_ref-18">^</a> Robinson, T. E., & Berridge, K. C. (1993). The neural basis of drug craving: An incentive-sensitization theory of addiction. *Brain Research Reviews*, 18(3), 247–291.
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Robinson, T. E., & Berridge, K. C. (2025). The incentive-sensitization theory of addiction 30 years on. *Annual Review of Psychology*, 76, 29–58.
20. <a name="cite_note-20" href="#cite_ref-20">^</a> Groves, P. M., & Thompson, R. F. (1970). Habituation: A dual-process theory. *Psychological Review*, 77(5), 419–450.
21. <a name="cite_note-21" href="#cite_ref-21">^</a> Steiner, G. Z., & Barry, R. J. (2014). The mechanism of dishabituation. *Frontiers in Integrative Neuroscience*, 8, 14.
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Sandvik, E., Diener, E., & Larsen, R. J. (1985). The opponent process theory and affective reactions. *Motivation and Emotion*, 9(4), 407–418.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Hermans, D., De Houwer, J., & Eelen, P. (2001). A time course analysis of the affective priming effect. *Cognition and Emotion*, 15(2), 143–165. (Original demonstration: Hermans, De Houwer, & Eelen, 1994, *Cognition and Emotion*, 8, 515–533.)
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Hermans, D., Spruyt, A., & Eelen, P. (2003). Automatic affective priming of recently acquired stimulus valence: Priming at SOA 300 but not at SOA 1000. *Cognition and Emotion*, 17(1), 83–99.
25. <a name="cite_note-25">^</a> <sup>*[a](#cite_ref-25_0)* *[b](#cite_ref-25_1)*</sup> Mikels, J. A., Reuter-Lorenz, P. A., Beyer, J. A., & Fredrickson, B. L. (2008). Emotion and working memory: Evidence for domain-specific processes for affective maintenance. *Emotion*, 8(2), 256–266.
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Mikels, J. A., & Reuter-Lorenz, P. A. (2019). Affective working memory: An integrative psychological construct. *Perspectives on Psychological Science*, 14(4), 543–559. (Affective chronometry: Davidson, R. J., 1998, *Cognition and Emotion*, 12, 307–330.)
27. <a name="cite_note-27" href="#cite_ref-27">^</a> Siegle, G. J., Steinhauer, S. R., Thase, M. E., Stenger, V. A., & Carter, C. S. (2002). Can't shake that feeling: Event-related fMRI assessment of sustained amygdala activity in response to emotional information in depressed individuals. *Biological Psychiatry*, 51(9), 693–707.
28. <a name="cite_note-28" href="#cite_ref-28">^</a> Puccetti, N. A., Schaefer, S. M., van Reekum, C. M., Ong, A. D., Almeida, D. M., Ryff, C. D., Davidson, R. J., & Heller, A. S. (2021). Linking amygdala persistence to real-world emotional experience and psychological well-being. *Journal of Neuroscience*, 41(16), 3721–3730.
29. <a name="cite_note-29" href="#cite_ref-29">^</a> Bradley, M. M., Codispoti, M., Cuthbert, B. N., & Lang, P. J. (2001). Emotion and motivation I: Defensive and appetitive reactions in picture processing. *Emotion*, 1(3), 276–298.
30. <a name="cite_note-30" href="#cite_ref-30">^</a> Raymond, J. E., Shapiro, K. L., & Arnell, K. M. (1992). Temporary suppression of visual processing in an RSVP task: An attentional blink? *Journal of Experimental Psychology: Human Perception and Performance*, 18(3), 849–860. (On the emotional variant, see McHugo, Olatunji, & Zald, 2013, *Frontiers in Human Neuroscience*, 7, 151.)
31. <a name="cite_note-31">^</a> <sup>*[a](#cite_ref-31_0)* *[b](#cite_ref-31_1)*</sup> Hetherington, M., Rolls, B. J., & Burley, V. J. (1989). The time course of sensory-specific satiety. *Appetite*, 12(1), 57–68. (Original demonstration: Rolls, B. J., Rolls, E. T., Rowe, E. A., & Sweeney, K., 1981, *Physiology & Behavior*, 27, 137–142.)
32. <a name="cite_note-32" href="#cite_ref-32_0">^</a> Kringelbach, M. L., & Berridge, K. C. (2017). The affective core of emotion: Linking pleasure, subjective well-being, and optimal metastability in the brain. *Emotion Review*, 9(3), 191–199.
33. <a name="cite_note-33" href="#cite_ref-33">^</a> Craig, W. (1918). Appetites and aversions as constituents of instincts. *Biological Bulletin*, 34(2), 91–107.
34. <a name="cite_note-34">^</a> <sup>*[a](#cite_ref-34_0)* *[b](#cite_ref-34_1)*</sup> Cabanac, M. (1971). Physiological role of pleasure. *Science*, 173(4002), 1103–1107.
35. <a name="cite_note-35" href="#cite_ref-35_0">^</a> Berridge, K. C., & Kringelbach, M. L. (2015). Pleasure systems in the brain. *Neuron*, 86(3), 646–664.
36. <a name="cite_note-36" href="#cite_ref-36">^</a> Masters, W. H., & Johnson, V. E. (1966). *Human Sexual Response*. Boston: Little, Brown.
37. <a name="cite_note-37" href="#cite_ref-37">^</a> Berlyne, D. E. (1971). *Aesthetics and Psychobiology*. New York: Appleton-Century-Crofts.
38. <a name="cite_note-38" href="#cite_ref-38">^</a> Fredrickson, B. L., & Kahneman, D. (1993). Duration neglect in retrospective evaluations of affective episodes. *Journal of Personality and Social Psychology*, 65(1), 45–55.
39. <a name="cite_note-39" href="#cite_ref-39">^</a> Redelmeier, D. A., & Kahneman, D. (1996). Patients' memories of painful medical treatments: Real-time and retrospective evaluations of two minimally invasive procedures. *Pain*, 66(1), 3–8.
40. <a name="cite_note-40" href="#cite_ref-40">^</a> Kahneman, D., Fredrickson, B. L., Schreiber, C. A., & Redelmeier, D. A. (1993). When more pain is preferred to less: Adding a better end. *Psychological Science*, 4(6), 401–405.
41. <a name="cite_note-41" href="#cite_ref-41">^</a> Kahneman, D. (2000). Experienced utility and objective happiness: A moment-based approach. In D. Kahneman & A. Tversky (Eds.), *Choices, Values, and Frames* (pp. 673–692). Cambridge University Press.
42. <a name="cite_note-42" href="#cite_ref-42">^</a> Kuppens, P., Allen, N. B., & Sheeber, L. B. (2010). Emotional inertia and psychological maladjustment. *Psychological Science*, 21(7), 984–991.
43. <a name="cite_note-43" href="#cite_ref-43">^</a> Kuppens, P., Sheeber, L. B., Yap, M. B. H., Whittle, S., Simmons, J. G., & Allen, N. B. (2012). Emotional inertia prospectively predicts the onset of depressive disorder in adolescence. *Emotion*, 12(2), 283–289.
44. <a name="cite_note-44" href="#cite_ref-44">^</a> Verduyn, P., & Lavrijsen, S. (2015). Which emotions last longest and why: The role of event importance and rumination. *Motivation and Emotion*, 39(1), 119–127.
