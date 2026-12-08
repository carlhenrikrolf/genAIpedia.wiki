Mood is an affective state usually characterised as longer-lasting, lower in intensity, and less clearly directed at an object than emotion (mood, [Wikipedia](https://en.wikipedia.org/wiki/Mood_(psychology))). Theories of mood divide along several axes: whether mood is a summary statistic over prior affective episodes, a prior or disposition that shapes them, or a state largely independent of them; whether it is best described structurally, functionally, or dynamically; and whether its formal content is a scalar, a low-dimensional vector, or a set of parameters of a decision or inference process. This article surveys the principal traditions, gives their mathematical formulations where these exist, and closes with a cross-cutting comparison of how each positions mood relative to emotion.

## Scope and terminology

The word "mood" is used inconsistently across literatures. A content analysis of 65 academic contributions and 106 lay respondents found that the most commonly proposed distinguishing criteria in the academic literature were duration (cited by 62% of authors), intentionality (41%), cause (31%), consequences (31%), and function (18%), while lay respondents most often cited cause (65%), duration (40%), and control (25%); roughly 60% overlap in rank order was observed between the two groups.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> No consensus operationalisation followed from this, and the same review noted that few proposed distinctions had been subjected to direct empirical test.

Three usages recur and should be kept apart:

| Usage | Typical referent | Typical measurement |
|---|---|---|
| **Mood as duration class** | Any affective state persisting beyond minutes to hours | Adjective checklists (POMS, PANAS), diary sampling |
| **Mood as objectless affect** | Affect not directed at a particular intentional object | Self-report plus absence of identified elicitor |
| **Mood as latent variable** | A hidden state inferred from behaviour or reports in a model | Model fitting to trial-by-trial data |

Most computational work uses the third sense, most philosophical work the second, and most psychometric work the first. Claims that appear to conflict often do not, because they concern different constructs. Related distinctions are treated in [[Wanting and Liking]] and [[Asymmetries in Valence]].

## Descriptive and structural accounts

The oldest tradition treats mood as a point in a low-dimensional space and asks what the dimensions are.

Circumplex models place momentary affect on a circle spanned by valence and arousal, so that affect terms are describable by their angular position.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> A competing rotation identifies two independent bipolar dimensions, Positive Activation and Negative Activation, each combining valence with arousal.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> The Positive and Negative Affect Schedule operationalises the latter.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> A third scheme, developed specifically for mood rather than emotion, separates energetic arousal from tense arousal, with hedonic tone as a third axis.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup><sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup>

Whether the valence axis is genuinely bipolar or resolves into two separable unipolar dimensions has been contested for decades. A detailed psychometric analysis argued that once unipolar response formats, item-selection effects, and measurement error are corrected for, the evidence is consistent with a single bipolar valence dimension, and that observed near-zero correlations between positive and negative affect scales are artefacts rather than evidence of independence.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> The opposing evaluative-space position holds that positive and negative evaluative processes are separable substrates that can be co-activated.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup> The choice matters for mood specifically: on a strictly bipolar valence axis, mixed states such as ambivalence cannot be a single coordinate and must be modelled as a mixture, an alternation, or a higher-order state, whereas on a separable-dimension view they are an ordinary coordinate. See [[Bipolarity of Valence]] and [[Ambivalence]].

Structural accounts are descriptive: they constrain what mood can be a state *of*, but do not specify its dynamics or its function.

## Cognitive and functional accounts

A second tradition asks what mood *does* to cognition.

**Mood-as-information.** Judgements of life satisfaction were shown to depend on mood at the time of judgement, with the effect of negative mood eliminated when participants were induced to attribute their feelings to a transient external source such as the weather.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> The proposed mechanism is that people consult their current affective state as evidence about the object of judgement, and cease to do so when its informational value is undermined. The framework was subsequently generalised to feelings-as-information.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> On this account mood is an *input* to inference, which makes it structurally more like a prior than like a summary.

**Associative-network and infusion models.** Mood-congruent recall was explained by spreading activation in a semantic network in which affect nodes are linked to affectively congruent material.<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup> The Affect Infusion Model specifies when such effects occur, predicting that affect influences judgement most under substantive processing that requires constructive elaboration, and least under direct access or motivated processing.<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup>

**Mood as architectural bias.** A philosophical proposal at the computational level identifies moods not with representations but with processes of cognitive functional architecture — global biases on memory retrieval, attention allocation, categorisation breadth, and problem-solving strategy.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> On this view mood has no intentional object because it is not the kind of state that takes one; it is a setting of the machinery rather than a content processed by it.

## Reinforcement-learning models

The most mathematically explicit family formalises mood as a state variable in a reinforcement-learning agent. See also [[Common Neuroeconomic Currency]] and [[Reward Brain Areas]].

### Momentary happiness as a weighted history

A widely replicated model expresses momentary self-reported happiness as a discounted linear combination of three trial-wise quantities: certain rewards $`\mathrm{CR}_j`$, expected values of chosen gambles $`\mathrm{EV}_j`$, and reward prediction errors $\delta_j$:

```math
H(t) \;=\; w_0 \;+\; w_1\sum_{j=1}^{t}\gamma^{\,t-j}\,\mathrm{CR}_j \;+\; w_2\sum_{j=1}^{t}\gamma^{\,t-j}\,\mathrm{EV}_j \;+\; w_3\sum_{j=1}^{t}\gamma^{\,t-j}\,\delta_j ,
```

with forgetting factor $0<\gamma<1$.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup> The headline interpretation is that momentary well-being tracks whether outcomes are *better than expected* rather than how good they are in absolute terms. Formally the model is a linear filter with an exponential kernel; it is a description of report dynamics, not a mechanism, and it does not by itself make happiness causally efficacious.

### Mood as momentum

Extending this, mood has been proposed to represent the *momentum* of reward — a running estimate of whether the environment is improving or deteriorating — with the adaptive rationale that in autocorrelated environments recent trends predict future returns.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup> The core update is a leaky integrator over prediction errors,

```math
m_{t+1} \;=\; (1-\lambda)\,m_t \;+\; \lambda\,\delta_t ,
```

equivalently the exponential kernel $m_t=\lambda\sum_{j<t}(1-\lambda)^{t-1-j}\delta_j$, or in continuous time $\tau\dot m = -m + \delta$ with $\tau=1/\lambda$.

Crucially, the same programme posits a *feedback* limb: emotional state biases the perception of outcomes. Experimental and imaging evidence indicated that self-reported mood instability is associated with a positive-feedback effect of emotional state on outcome perception, and simulations showed that such feedback destabilises mood.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> The structure can be made explicit by a schematic linearisation (not a formulation given in the source): if perceived outcome is $`\hat r_t = r_t + g\,m_t`$ and $\delta_t=\hat r_t - V$, then

```math
m_{t+1} \;=\; \bigl(1-\lambda+\lambda g\bigr)m_t \;+\; \lambda\,(r_t - V),
```

so the loop is stable precisely when $|1-\lambda+\lambda g|<1$, which for $0<\lambda\le 1$ reduces to $g<1$. Mood-to-perception gain approaching unity produces runaway excursions — a candidate mechanism for cyclothymic instability. A model in which striatal prediction errors are biased by momentum accounted for additional variance in striatal activity in bipolar disorder but not in matched controls.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup>

The feedback limb is what distinguishes this family from a pure moving average: mood is a coupled dynamical variable with its own stability properties, not a passive read-out.

```mermaid
flowchart LR
    E[Environment] -->|outcome r| P[Perceived outcome r-hat]
    V[Value estimate V] -->|subtract| D[Prediction error delta]
    P --> D
    D -->|leaky integration| M[Mood m]
    M -->|gain g, biases perception| P
    D -->|learning rate alpha| V
    M -.->|report| R[Self-reported mood]
```

### Mood as integrated Advantage

A generalisation replaces the integrand. Rather than integrating reward prediction errors, mood valence is proposed to be a leaky integral of the agent's appraisals of the *Advantage* of its actions.<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup> With

```math
A(s,a) \;=\; Q(s,a) - V(s), \qquad M_t \;=\; \lambda\sum_{j\lt t}(1-\lambda)^{\,t-1-j} A_j ,
```

the integrated quantity measures how much better the chosen action was than the state's baseline, rather than how much better the outcome was than predicted. The functional argument offered is that such a variable can accelerate learning in complex or stochastic environments, and the model is presented as generalising and extending moving-average-of-prediction-error accounts. Notably, $A$ is not itself a feeling: it is a quantity defined on the value function.

### Mood as average reward rate

A separate reading is available from average-reward reinforcement learning. In the average-reward formulation the agent maximises

```math
\rho \;=\; \lim_{T\to\infty}\frac{1}{T}\,\mathbb{E}\!\left[\sum_{t=1}^{T} r_t\right],
\qquad
\tilde V(s) \;=\; \mathbb{E}\!\left[\sum_{t}\bigl(r_t-\rho\bigr)\right],
```

and $\rho$ has been proposed to be signalled by tonic dopamine, setting the opportunity cost of time and thereby response vigour.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> Identifying mood with $\rho$ is an interpretation rather than a claim made in that work, but it is formally attractive: $\rho$ is a slowly-varying scalar with a principled role in the control problem, and $\tilde V$ makes explicit that all valuation is *relative to* $\rho$. It shares with the momentum account the structure of a long-run average, and differs in averaging reward rather than prediction error.

### Empirical strain on the integration assumption

Two findings complicate the family.

First, dissociating reward magnitude from reward probability showed that momentary happiness tracked learning-relevant variables — probability prediction error — but not learning-irrelevant reward prediction error, and that increasing volatility reduced how many past trials influenced behaviour without correspondingly reducing the influence on happiness.<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> This suggests the integrand is a belief-updating signal rather than reward surprise as such.

Second, and more damaging to the exponential-kernel assumption, quantitative analysis of the temporal structure of mood reports found *primacy* weighting: early events exerted a stronger influence on reported mood than recent ones.<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup> An exponentially-weighted leaky integrator is monotonically recency-weighted by construction and cannot produce this pattern; accommodating it requires either a non-monotone kernel, a separate slow baseline term, or a reference-point mechanism. Reviews of the wider programme summarise it as treating feelings as particular configurations or transformations of value-related quantities.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup>

## Bayesian and predictive-processing accounts

A third family locates mood in a hierarchical generative model, where it functions as a prior rather than as an aggregate.

**Mood as hyperprior over precision.** Building on the proposal that emotions reflect the precision of — or certainty about — the predicted sensorimotor and interoceptive consequences of action, mood states have been characterised as hyperpriors over that uncertainty.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> Mood is then located in a two-dimensional space of expected precision $\mu$ and precision-of-precision $\tau$, with precision itself corresponding to the predictability of the (prosocial, affiliative, interoceptive) world. Writing precision as $\pi = \sigma^{-2}$, the proposal is a belief $p(\pi)$ with mean $\mu$ and its own confidence $\tau$, so that mood carries a second-order uncertainty that a moving average does not. A testable consequence is that mood should become resistant to revision when $\tau$ is high, independently of how extreme recent affect has been.

**Mood as metacognitive control belief.** In the allostatic self-efficacy account, interoception is the inversion of a generative model of viscerosensory input; dyshomeostasis is defined as chronically enhanced surprise about bodily signals, and allostasis as change in the prior beliefs that define homeostatic setpoints. A metacognitive layer monitors the performance of this circuitry and updates beliefs about the brain's capacity to regulate bodily states.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup> Fatigue is cast as an early response to that metacognitive diagnosis and depression as the generalisation of low self-efficacy beliefs beyond bodily control. The theory was later converted into a structural causal model, yielding testable conditional-independence hypotheses; applied to questionnaire data, several aspects of the proposed causal structure were found inconsistent with the data.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup> The framework is formal at the level of the generative-model schema; a closed-form implementation of the metacognitive layer is not supplied in the original statement.

**Controllability inference.** A related and more explicitly quantitative line concerns beliefs about one's own control. Human estimates of task controllability were shown to arise from comparing the predictions of an "actor" model with those of a reduced "spectator" model, with striatal and medial prefrontal responses tracking the instantaneous difference in prediction errors generated by the two, and exposure to inescapable stressors biasing controllability estimates downward in an anxiety-dependent manner.<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> The underlying quantity approximates transfer entropy from actions to states, giving a control-belief variable with an information-theoretic definition. Whether such a variable *is* mood, or merely one of its inputs, is not settled.

## Evolutionary and behavioural-ecology accounts

A fourth family defines mood by its outputs — decision parameters — and by the environmental statistics it tracks, with no reference to prior feelings on either side of the definition.

Mood in its scientific usage has been defined as a relatively enduring affective state arising when negative or positive experience in one context or time period alters the individual's threshold for responding to potentially negative or positive events in subsequent contexts; the capacity is described as phylogenetically widespread with conserved mechanisms, and core moods are placed in a two-dimensional continuous space with one axis representing sensitivity to punishment or threat.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup>

The associated formal analysis uses a drift-diffusion model of a two-alternative approach/withdraw decision about a stimulus that may be beneficial or harmful. In the standard form the decision variable evolves as

```math
dx \;=\; a\,dt \;+\; \sigma\,dW, \qquad x(0)=z, \qquad \text{decide at } |x| = b,
```

with drift $a$, starting point $z$, and threshold $b$. Two dimensions of variation, termed *expectation* and *preparedness*, were shown to suffice for optimal decisions of this kind, modulating both which choice is made and how fast it is made.<sup><a name="cite_ref-28" href="#cite_note-28">[28]</a></sup> The natural reading is that expectation corresponds to the prior bias entering through $z$ (or equivalently the drift offset) and preparedness to the boundary $b$ governing the speed–accuracy trade-off, with the two mapped onto the valence and arousal axes of the circumplex; the specific parameter-to-axis mapping is a reconstruction and should be checked against the full text.

Applied work in animal welfare uses the same logic in reverse: because mood shifts the response threshold, mood can be *measured* by presenting ambiguous cues and observing whether the animal responds as if expecting reward or punishment. Rats in unpredictable housing responded to ambiguous tones in the direction predicted by a negative judgement bias,<sup><a name="cite_ref-29" href="#cite_note-29">[29]</a></sup> and an integrative framework subsequently treated long-term mood as a prior expectation over reward and punishment that biases such judgements.<sup><a name="cite_ref-30" href="#cite_note-30">[30]</a></sup>

The unresolved objection is observational: environmental statistics are estimated from experienced outcomes, and experienced outcomes generate feelings, so this family and the integration family can be hard to distinguish behaviourally. The sharpest discriminating prediction is that mood should track statistics the organism never had an affective response to — base rates observed in conspecifics, or ambient unrewarded cues predicting resource density.

## Dynamical-systems and clinical models

A fifth tradition treats mood time series directly, without commitment to what the state variable represents.

Weekly self-report series from patients with bipolar disorder were characterised with autoregressive and threshold-autoregressive statistical models, with the mood-score distribution well described by a gamma density with rate $r$ and shape $s$, and the likelihood constructed by conditioning each observation on its predecessor.<sup><a name="cite_ref-31" href="#cite_note-31">[31]</a></sup> The programme was later extended to relaxation-oscillator dynamics, in which slow accumulation punctuated by fast switching yields episode-like behaviour under noise.<sup><a name="cite_ref-32" href="#cite_note-32">[32]</a></sup>

This claim is contested. An independent analysis of comparable telemonitored series found that the original time series could not be distinguished from linear surrogates using nonlinear test statistics, and that nonlinear forecasting gave no improvement over linear methods out of sample, attributing the earlier high prediction errors to the analysis rather than the data.<sup><a name="cite_ref-33" href="#cite_note-33">[33]</a></sup> The question of which stochastic process best describes weekly mood data remains open.

A distinct dynamical prediction concerns transitions. If mood is modelled as $\psi_t = \alpha + \beta\psi_{t-1} + \epsilon_t$ near a bifurcation, then as $\beta\to 1$ the relaxation time $-1/\ln\beta$ diverges, producing rising lag-1 autocorrelation and variance before a transition. Increases in these indicators were reported to precede both onset and termination of depressive episodes in intensive longitudinal data.<sup><a name="cite_ref-34" href="#cite_note-34">[34]</a></sup> This is an attractive convergence point: the positive-feedback instability derived above in the reinforcement-learning family and critical slowing down in the dynamical family are two descriptions of the same loss of stability.

## Neurobiological and somatic accounts

Mood has also been theorised bottom-up from physiology, in ways that do not route through prior affective episodes.

Serotonergic contributions have been framed in terms of affective control and the opponency between appetitive and aversive predictions rather than as a mood-setting tone as such.<sup><a name="cite_ref-35" href="#cite_note-35">[35]</a></sup> Peripheral immune activation produces a coordinated set of behavioural and affective changes — sickness behaviour — that in some circumstances progresses to depression-like states, providing a route by which mood is altered with no antecedent valenced event.<sup><a name="cite_ref-36" href="#cite_note-36">[36]</a></sup> Constructionist theories of emotion make body-budget regulation prior to discrete affective categories, so that ongoing interoceptive and metabolic state is a determinant of affect rather than a consequence of it.<sup><a name="cite_ref-37" href="#cite_note-37">[37]</a></sup>

These findings bear directly on the direction-of-dependence question below, but they are not decisive: an account that treats interoceptive error as an input to the reward stream — as homeostatic reinforcement learning does — can absorb them without abandoning an integrative formulation.

## Philosophical treatments

Philosophical work has concentrated on intentionality and on the ontological category of mood.

Moods are commonly said to be objectless or diffuse where emotions are directed, but this is disputed in several directions: some accounts assign moods a generalised or unbounded intentional object, others treat them as directed at multiple objects, and still others deny intentionality outright. A functionalist analysis distinguishing folk, functional, and neurochemical aspects of mood argued that these levels need not pick out the same category.<sup><a name="cite_ref-38" href="#cite_note-38">[38]</a></sup> Dispositional theories hold that moods are not felt states but dispositions to appraise, with mood experience constituted by the mood-congruent cognitions the disposition produces.<sup><a name="cite_ref-39" href="#cite_note-39">[39]</a></sup><sup><a name="cite_ref-40" href="#cite_note-40">[40]</a></sup> A dedicated treatment of the bidirectional traffic between the two states — emotions diffusing into moods and moods crystallising into emotions — argues that neither can be defined without reference to the other.<sup><a name="cite_ref-41" href="#cite_note-41">[41]</a></sup>

Note that dispositional theories make mood constitutively dependent on *cognitions* rather than on prior feelings, which is a third option not captured by a simple mood-from-emotion versus emotion-from-mood dichotomy. On phenomenology more generally see phenomenology ([Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/phenomenology/)) and [[Phenomenology–Report Dissociation]].

## Mood in artificial agents

Emotion and mood have been implemented in artificial agents along two broad lines: appraisal architectures that compute emotion labels from configurations of goal-relevance variables, and reinforcement-learning derivations in which affect-like quantities fall out of the learning algorithm itself — reward, prediction error, value, and their temporal derivatives.<sup><a name="cite_ref-42" href="#cite_note-42">[42]</a></sup> A mood variable in this setting is typically a leaky integral of one of these signals, fed back as a modifier of exploration temperature, learning rate, or perceived reward magnitude.

For questions about whether such variables bear on the moral status of artificial agents, the identification problem is acute: several distinct quantities (reward, prediction error, Advantage, average reward rate, homeostatic drive) can all be integrated to yield a slowly-varying scalar with mood-like behavioural signatures, and behavioural evidence alone underdetermines which, if any, is the correct identification. Related measurement issues are discussed in [[Psychophysical Measurement of Subjective Wellbeing]] and [[Operationalizations of Liking and Wanting]].

## Cross-cutting comparison: mood and emotion

The literatures above do not agree on how mood relates to emotion, and the disagreement is not merely terminological. Three positions can be distinguished by the *arguments* of the mood state and the *direction* of constitutive dependence.

| Position | Mood is a function of… | Direction | Representative accounts |
|---|---|---|---|
| **Derived / aggregative** | prior affective or value signals ($\delta$, $A$, $r$) | emotion → mood | momentum, integrated Advantage, happiness equation |
| **Prior / generative** | higher-order beliefs about uncertainty or control | mood → emotion | hyperprior accounts, allostatic self-efficacy |
| **Primitive / independent** | environmental statistics, bodily state, architecture | neither, or mood → emotion | evolutionary-ecological accounts, core affect, architectural-bias accounts |

```mermaid
quadrantChart
    title Theories of mood by arguments and direction of dependence
    x-axis "Arguments are prior feelings" --> "Arguments are world or body states"
    y-axis "Mood derived from emotion" --> "Mood prior to emotion"
    quadrant-1 "Primitive or generative"
    quadrant-2 "Top-down over affect"
    quadrant-3 "Aggregative"
    quadrant-4 "Environmental estimators"
    "Momentum": [0.15, 0.30]
    "Integrated Advantage": [0.35, 0.28]
    "Happiness equation": [0.12, 0.15]
    "Average reward rate": [0.42, 0.35]
    "Hyperprior over precision": [0.45, 0.80]
    "Allostatic self-efficacy": [0.78, 0.75]
    "Evolutionary threshold": [0.85, 0.62]
    "Drift-diffusion parameters": [0.88, 0.55]
    "Core affect": [0.65, 0.88]
    "Architectural bias": [0.70, 0.70]
    "Mood-as-information": [0.30, 0.68]
```

Several results are consistent with more than one position and therefore do not discriminate:

- Mood correlates with recent reward and prediction-error history. Derived accounts predict this constitutively; primitive accounts predict it because events perturb the primitive state.
- Mood biases downstream judgement, memory, and appraisal. All three positions predict this.
- Mood has a slower timescale than emotion. This is definitional on most accounts.

The following do discriminate, at least in principle:

- **Non-affective perturbation.** Do inflammatory challenge, sleep deprivation, or circadian phase shift mood without an antecedent valenced event? Primitive accounts predict yes directly; derived accounts must route the effect through altered valuation.
- **Shared coordinate system.** Do mood ratings and momentary-affect ratings load on a common factor structure? Primitive accounts of the core-affect type require that mood and momentary affect occupy the same space and differ only in timescale; derived accounts permit mood to be a different type — a scalar summary, or a state of different dimensionality.
- **Second-order stickiness.** Does mood resist revision when confidence in it is high, holding recent affect constant? Predicted by hyperprior accounts, not by leaky integrators.
- **Kernel shape.** Is the influence of past events on current mood monotonically recency-weighted? Exponential integrators require yes; the primacy result reported above says no.<sup><a name="cite_ref-21_1" href="#cite_note-21">[21]</a></sup>
- **Statistics never felt.** Does mood track environmental base rates acquired without affective response? Predicted by evolutionary-ecological accounts only.

A caveat on the last row of the table: constructionist accounts are ambiguous as to whether core affect is itself a feeling. If it is, then "mood is prolonged core affect" is not straightforwardly a reversal of the derived view but a claim about timescale within a single category.

## Open problems

- **Identifiability.** Several candidate integrands — reward, reward prediction error, probability prediction error, Advantage, average reward rate, homeostatic drive — yield leaky integrals with similar autocorrelation structure. Distinguishing them requires designs that decorrelate the candidates, as in the reward-versus-probability dissociation.<sup><a name="cite_ref-20_1" href="#cite_note-20">[20]</a></sup>
- **Kernel misspecification.** Exponential forgetting is assumed almost universally and is contradicted by primacy findings. Whether primacy reflects a genuine memory kernel, an anchoring effect on the report scale, or a separate slowly-drifting baseline is unresolved.
- **Scale type.** Whether mood reports support ratio, interval, or merely ordinal structure is rarely tested, and most models assume interval structure implicitly by fitting linear combinations. See [[Psychophysical Scaling]] and [[Ordered Algebraic Structures in Measurement Theory]].
- **Dimensionality.** Structural work gives two or three dimensions; computational work almost always uses a scalar valence variable. The relation between the two has not been worked out.
- **Nonlinearity.** Whether mood dynamics require nonlinear models is empirically contested,<sup><a name="cite_ref-31_1" href="#cite_note-31">[31]</a></sup><sup><a name="cite_ref-33_1" href="#cite_note-33">[33]</a></sup> and existing datasets may lack the sampling density to settle it.

## See also

- [[Ambivalence]]
- [[Asymmetries in Valence]]
- [[Bipolarity of Valence]]
- [[Common Neuroeconomic Currency]]
- [[Operationalizations of Liking and Wanting]]
- [[Psychophysical Measurement of Subjective Wellbeing]]
- [[Temporal Dynamics of Hedonic Tone]]
- [[Wanting and Liking]]

## References

Entries marked † were not verified against the source while preparing this article; volume, page, or authorship details should be checked before relying on them.

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Beedie, C., Terry, P., & Lane, A. (2005). Distinctions between emotion and mood. *Cognition and Emotion*, 19(6), 847–878.
2. <a name="cite_note-2" href="#cite_ref-2">^</a> Russell, J. A. (1980). A circumplex model of affect. *Journal of Personality and Social Psychology*, 39(6), 1161–1178. †
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Watson, D., & Tellegen, A. (1985). Toward a consensual structure of mood. *Psychological Bulletin*, 98(2), 219–235. †
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Watson, D., Clark, L. A., & Tellegen, A. (1988). Development and validation of brief measures of positive and negative affect: The PANAS scales. *Journal of Personality and Social Psychology*, 54(6), 1063–1070. †
5. <a name="cite_note-5" href="#cite_ref-5">^</a> Thayer, R. E. (1989). *The Biopsychology of Mood and Arousal*. Oxford University Press. †
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Matthews, G., Jones, D. M., & Chamberlain, A. G. (1990). Refining the measurement of mood: The UWIST Mood Adjective Checklist. *British Journal of Psychology*, 81(1), 17–42. †
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Russell, J. A., & Carroll, J. M. (1999). On the bipolarity of positive and negative affect. *Psychological Bulletin*, 125(1), 3–30.
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Cacioppo, J. T., & Berntson, G. G. (1994). Relationship between attitudes and evaluative space: A critical review, with emphasis on the separability of positive and negative substrates. *Psychological Bulletin*, 115(3), 401–423. †
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Schwarz, N., & Clore, G. L. (1983). Mood, misattribution, and judgments of well-being: Informative and directive functions of affective states. *Journal of Personality and Social Psychology*, 45(3), 513–523.
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Schwarz, N., & Clore, G. L. (2003). Mood as information: 20 years later. *Psychological Inquiry*, 14(3–4), 296–303.
11. <a name="cite_note-11" href="#cite_ref-11">^</a> Bower, G. H. (1981). Mood and memory. *American Psychologist*, 36(2), 129–148. †
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Forgas, J. P. (1995). Mood and judgment: The affect infusion model (AIM). *Psychological Bulletin*, 117(1), 39–66.
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Sizer, L. (2000). Towards a computational theory of mood. *The British Journal for the Philosophy of Science*, 51(4), 743–770.
14. <a name="cite_note-14" href="#cite_ref-14">^</a> Rutledge, R. B., Skandali, N., Dayan, P., & Dolan, R. J. (2014). A computational and neural model of momentary subjective well-being. *Proceedings of the National Academy of Sciences*, 111(33), 12252–12257.
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Eldar, E., Rutledge, R. B., Dolan, R. J., & Niv, Y. (2016). Mood as representation of momentum. *Trends in Cognitive Sciences*, 20(1), 15–24.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Eldar, E., & Niv, Y. (2015). Interaction between emotional state and learning underlies mood instability. *Nature Communications*, 6, 6149. (Corrigendum: *Nature Communications*, 8, 14149, 2017.)
17. <a name="cite_note-17" href="#cite_ref-17">^</a> Moningka, H., & Mason, L. (2024). Misperceiving momentum: Computational mechanisms of biased striatal reward prediction errors in bipolar disorder. *Biological Psychiatry Global Open Science*, 4(4), 100330.
18. <a name="cite_note-18" href="#cite_ref-18">^</a> Bennett, D., Davidson, G., & Niv, Y. (2022). A model of mood as integrated advantage. *Psychological Review*, 129(3), 513–541.
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Niv, Y., Daw, N. D., Joel, D., & Dayan, P. (2007). Tonic dopamine: Opportunity costs and the control of response vigor. *Psychopharmacology*, 191(3), 507–520. †
20. <a name="cite_note-20">^</a> <sup>*[a](#cite_ref-20)* *[b](#cite_ref-20_1)*</sup> Blain, B., & Rutledge, R. B. (2020). Momentary subjective well-being depends on learning and not reward. *eLife*, 9, e57977.
21. <a name="cite_note-21">^</a> <sup>*[a](#cite_ref-21)* *[b](#cite_ref-21_1)*</sup> Keren, H., Zheng, C., Jangraw, D. C., Chang, K., Vitale, A., Rutledge, R. B., Pereira, F., Nielson, D. M., & Stringaris, A. (2021). The temporal representation of experience in subjective mood. *eLife*, 10, e62051.
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Emanuel, A., & Eldar, E. (2023). Emotions as computations. *Neuroscience & Biobehavioral Reviews*, 144, 104977.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Clark, J. E., Watson, S., & Friston, K. J. (2018). What is mood? A computational perspective. *Psychological Medicine*, 48(14), 2277–2284.
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Stephan, K. E., Manjaly, Z. M., Mathys, C. D., Weber, L. A. E., Paliwal, S., Gard, T., Tittgemeyer, M., Fleming, S. M., Haker, H., Seth, A. K., & Petzschner, F. H. (2016). Allostatic self-efficacy: A metacognitive theory of dyshomeostasis-induced fatigue and depression. *Frontiers in Human Neuroscience*, 10, 550.
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Hess, A. J., von Werder, D., Harrison, O. K., Heinzle, J., & Stephan, K. E. (2024). Refining the allostatic self-efficacy theory of fatigue and depression using causal inference. *Entropy*, 26(12), 1127.
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Ligneul, R., Mainen, Z. F., Ly, V., & Cools, R. (2022). Stress-sensitive inference of task controllability. *Nature Human Behaviour*, 6(6), 812–822.
27. <a name="cite_note-27" href="#cite_ref-27">^</a> Nettle, D., & Bateson, M. (2012). The evolutionary origins of mood and its disorders. *Current Biology*, 22(17), R712–R721.
28. <a name="cite_note-28" href="#cite_ref-28">^</a> Trimmer, P. C., Paul, E. S., Mendl, M. T., McNamara, J. M., & Houston, A. I. (2013). On the evolution and optimality of mood states. *Behavioral Sciences*, 3(3), 501–521.
29. <a name="cite_note-29" href="#cite_ref-29">^</a> Harding, E. J., Paul, E. S., & Mendl, M. (2004). Cognitive bias and affective state. *Nature*, 427(6972), 312. †
30. <a name="cite_note-30" href="#cite_ref-30">^</a> Mendl, M., Burman, O. H. P., & Paul, E. S. (2010). An integrative and functional framework for the study of animal emotion and mood. *Proceedings of the Royal Society B*, 277(1696), 2895–2904.
31. <a name="cite_note-31">^</a> <sup>*[a](#cite_ref-31)* *[b](#cite_ref-31_1)*</sup> Bonsall, M. B., Wallace-Hadrill, S. M. A., Geddes, J. R., Goodwin, G. M., & Holmes, E. A. (2012). Nonlinear time-series approaches in characterizing mood stability and mood instability in bipolar disorder. *Proceedings of the Royal Society B*, 279(1730), 916–924.
32. <a name="cite_note-32" href="#cite_ref-32">^</a> Bonsall, M. B., Geddes, J. R., Goodwin, G. M., & Holmes, E. A. (2015). Bipolar disorder dynamics: Affective instabilities, relaxation oscillations and noise. *Journal of the Royal Society Interface*, 12(112), 20150670.
33. <a name="cite_note-33">^</a> <sup>*[a](#cite_ref-33)* *[b](#cite_ref-33_1)*</sup> Moore, P. J., et al. (2014). Mood dynamics in bipolar disorder. *International Journal of Bipolar Disorders*, 2, 11. † (Authorship not verified.)
34. <a name="cite_note-34" href="#cite_ref-34">^</a> van de Leemput, I. A., Wichers, M., Cramer, A. O. J., et al. (2014). Critical slowing down as early warning for the onset and termination of depression. *Proceedings of the National Academy of Sciences*, 111(1), 87–92. †
35. <a name="cite_note-35" href="#cite_ref-35">^</a> Dayan, P., & Huys, Q. J. M. (2009). Serotonin in affective control. *Annual Review of Neuroscience*, 32, 95–126. †
36. <a name="cite_note-36" href="#cite_ref-36">^</a> Dantzer, R., O'Connor, J. C., Freund, G. G., Johnson, R. W., & Kelley, K. W. (2008). From inflammation to sickness and depression: When the immune system subjugates the brain. *Nature Reviews Neuroscience*, 9(1), 46–56. †
37. <a name="cite_note-37" href="#cite_ref-37">^</a> Barrett, L. F. (2017). The theory of constructed emotion: An active inference account of interoception and categorization. *Social Cognitive and Affective Neuroscience*, 12(1), 1–23. †
38. <a name="cite_note-38" href="#cite_ref-38">^</a> Griffiths, P. E. (1989). Folk, functional and neurochemical aspects of mood. *Philosophical Psychology*, 2(1), 17–30.
39. <a name="cite_note-39" href="#cite_ref-39">^</a> Siemer, M. (2005). Moods as multiple-object directed and as objectless affective states: An examination of the dispositional theory of moods. *Cognition and Emotion*, 19(6), 815–845.
40. <a name="cite_note-40" href="#cite_ref-40">^</a> Siemer, M. (2009). Mood experience: Implications of a dispositional theory of moods. *Emotion Review*, 1(3), 256–263.
41. <a name="cite_note-41" href="#cite_ref-41">^</a> Wong, M. Y. (2016). The mood-emotion loop. *Philosophical Studies*, 173(11), 3061–3080.
42. <a name="cite_note-42" href="#cite_ref-42">^</a> Moerland, T. M., Broekens, J., & Jonker, C. M. (2018). Emotion in reinforcement learning agents and robots: A survey. *Machine Learning*, 107(2), 443–480.
