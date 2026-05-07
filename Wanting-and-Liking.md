**Wanting** and **liking** are two dissociable components of reward identified by neuroscientist Kent Berridge and colleagues. Wanting refers to the motivational pull toward a stimulus — its incentive salience — while liking refers to its hedonic impact, the subjective or objective pleasure it produces. The two can come apart dramatically: addiction is characterised by inflated wanting alongside potentially diminished liking; salt-depleted rodents intensely want salt before they have learned to like it. The distinction challenges the assumption, common in neuroeconomics and everyday language, that reward is a single unified quantity.

## Background

The distinction was developed systematically in a series of papers by Berridge and Terry Robinson from the early 1990s onwards. The foundational statement is Berridge & Robinson (2003).<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> A comprehensive synthesis appears in Berridge & Kringelbach (2015).<sup><a name="cite_ref-2_0" href="#cite_note-2">[2]</a></sup>

Berridge treats reward as a composite of three dissociable components: **liking** (hedonic impact), **wanting** (incentive salience, motivational pull), and **learning** (Pavlovian and instrumental associations). Each has a distinct neural substrate, and each can be selectively amplified or suppressed without proportional effects on the others.

The framework uses scare quotes — "liking" and "wanting" — to flag the distinction between the objective, sub-personal processes that can be measured behaviourally and neurally, and the folk-psychological concepts that may or may not track them. Objective liking can occur without conscious pleasure; objective wanting can occur without conscious desire.

## Neural substrates

### Liking

Liking is generated in a small set of anatomically restricted **hedonic hotspots**. In rodents, these include:

- The medial shell of the **nucleus accumbens** (NAc shell)
- The **ventral pallidum**
- Possibly the **orbitofrontal cortex** (OFC)
- A region of the **parabrachial nucleus** in the brainstem

Opioid, endocannabinoid, or GABA agonist microinjections into these hotspots selectively enhance orofacial liking reactions (tongue protrusions, lip-licking) to sweet tastes without equivalently boosting intake or instrumental responding. Conversely, opioid antagonism in these regions reduces liking reactions. The hotspots are notably small relative to the structures that contain them — most of the NAc shell, for instance, is not a hedonic hotspot.

Measurement in animals relies on **taste reactivity**: the pattern of orofacial expressions elicited by intraoral infusion of a tastant.<sup><a name="cite_ref-3_0" href="#cite_note-3">[3]</a></sup> Positive reactions (tongue protrusions, paw-licks) track liking; aversive reactions (gapes, headshakes, chin-rubs) track disliking. This provides an objective, pre-linguistic readout of hedonic impact that can be used across mammalian species, including human newborns.

### Wanting

Wanting is mediated by **mesolimbic dopaminergic projections** from the ventral tegmental area (VTA) to a broader distributed network including:

- **Nucleus accumbens core** (as distinct from the medial shell)
- **Central amygdala**
- **Dorsal striatum**
- **Prefrontal regions**

Dopamine release in this system encodes incentive salience — the motivational "oomph" that makes a stimulus attractive and approach-worthy — rather than hedonic pleasure. Critically, dopamine neurons respond to reward-predicting cues and to unexpected rewards; this is the temporal-difference prediction-error signal identified by Wolfram Schultz and extensively modelled in reinforcement learning.

Wanting is substantially more distributed anatomically than liking. Berridge & Kringelbach characterise wanting as a general-purpose system that can be engaged by diverse reward categories — food, drugs, sex, social stimuli — while liking hotspots in animals appear predominantly gustatory, though the theoretical framework predicts hotspots for other modalities.<sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup>

## The dissociation

The wanting/liking distinction matters because the two components can be selectively manipulated:

**Wanting without liking.** Amphetamine and other dopamine-enhancing drugs reliably increase instrumental responding, cue-reactivity, and approach behaviour (wanting measures) without proportionally increasing pleasantness ratings or orofacial liking reactions.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> In addiction, compulsive drug-seeking (wanting) can persist and intensify even as the subjective pleasure from the drug (liking) diminishes — a phenomenon Berridge & Robinson describe as a core feature of addictive motivation.

**Liking without wanting.** Opioid microinjection into NAc shell hotspots enhances liking reactions without proportionally increasing intake or breakpoint on progressive-ratio schedules. Animals like more but do not necessarily work harder.

**State-dependent revaluation: the Dead Sea salt experiment.** The clearest demonstration that wanting can be reassigned by physiological state alone — without any new learning about the cue or its outcome — comes from a series of sodium-depletion experiments by Berridge and colleagues. In Robinson & Berridge (2013),<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup> rats were Pavlovian-conditioned in a normal sodium-replete state to associate a lever cue with intra-oral delivery of an extremely concentrated NaCl solution — roughly three times the concentration of seawater, comparable to Dead Sea brine. In sated rats this stimulus is intensely aversive: taste reactivity shows gapes, headshakes, and chin-rubs (disliking), and the lever cue acquires no positive associative value. The animals were then made sodium-depleted for the first time in their lives (furosemide plus a low-sodium diet) and tested in extinction, with the lever presented but no salt actually delivered. Despite never having experienced the cue or the salt as anything but aversive, depleted rats immediately approached, sniffed, and gnawed the lever on the very first depleted test — wanting it. The flip from repulsion to attraction occurred before any new learning could take place, and before the animals had retasted the salt and re-evaluated its hedonic impact.

The Dead Sea salt result is widely treated as a clean dissociation between learned cached value and currently expressed wanting. A purely model-free reinforcement-learning agent cannot reproduce it: cached cue–outcome values were established under conditions in which the outcome had negative utility, and a model-free agent should approach the lever only after re-experiencing the salt under the new state and updating those caches. Dayan & Berridge (2014) place the finding among the strongest pieces of evidence for a model-based-like contribution to Pavlovian valuation in rats, alongside outcome-revaluation and conditioned-taste-aversion paradigms.<sup><a name="cite_ref-9_0" href="#cite_note-9">[9]</a></sup> The mechanistic neural account is given by Tindell et al. (2009),<sup><a name="cite_ref-6_0" href="#cite_note-6">[6]</a></sup> who recorded ventral-pallidal neurons whose firing to the lever cue switched sign on the first depleted trial, in step with behaviour. The competing computational interpretation due to Zhang et al. — in which a state parameter rescales cached values directly without a full world model — is discussed in the next section.

The more general hunger/satiety case is documented in Berridge (1991).<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> Hunger amplifies positive liking reactions but does not reduce aversive reactions to bitter tastes — an asymmetry that bears on theories of alliesthesia.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup>

## Computational model: dynamic incentive salience

Zhang et al. (2009) proposed a formal computational model of incentive salience designed to capture exactly the dissociations the wanting/liking framework predicts.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> The central move is to factorise the value of a cued reward into two terms: a learned, model-free Pavlovian or temporal-difference cache $V(s)$ that records the historical association between the cue and the outcome's hedonic impact, and a multiplicative state parameter $\kappa$ that scales that cache by the organism's current physiological need. Wanting at time $t$ is then not the cached value itself but the product $\kappa(t) \cdot V(s)$ — a dynamic, state-rescaled signal that can change instantaneously with physiology even when the underlying associative cache is unchanged.

The model fits the single-unit ventral-pallidum recordings of Tindell et al. (2009).<sup><a name="cite_ref-6_1" href="#cite_note-6">[6]</a></sup> Individual neurons that previously coded the lever cue with negative or neutral firing rates upgrade their firing on the first sodium-depleted trial, in step with the behavioural switch from disliking to wanting and ahead of any retasting of the salt. The κ parameter is naturally identified with mesolimbic dopaminergic gain modulated by hypothalamic and brainstem signals about sodium status; $V(s)$ corresponds to learned associative value; their product is the moment-by-moment incentive salience that drives approach.

Because $\kappa$ multiplies $V$ across the entire learned representation rather than re-deriving values via an explicit forward model of cue → outcome → utility, the Zhang model is sometimes described as a **model-based-like** mechanism that mimics revaluation effects without literal model-based planning. Dayan & Berridge (2014) review the Pavlovian revaluation literature and argue that the salt-depletion result of Robinson & Berridge (2013), together with outcome-devaluation and taste-aversion findings, most likely involves a mixture of true model-based inference and the $\kappa$-style incentive-salience reweighting captured by Zhang et al.; the two contributions are difficult to dissociate behaviourally and may both be operative in any given animal.<sup><a name="cite_ref-9_1" href="#cite_note-9">[9]</a></sup><sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup>

## The "aura of euphoria"

Berridge & Kringelbach note that intensified wanting can be misappraised by the experiencing subject as pleasure.<sup><a name="cite_ref-2_2" href="#cite_note-2">[2]</a></sup> They describe incentive salience as carrying an "aura of euphoria" — not because wanting is pleasant in the liking sense, but because the felt quality of strong motivation (heightened attention, engagement, approach readiness) can be introspectively confused with hedonic pleasure.

This matters for measurement. Paradigms that rely on self-report — including most fMRI-based value-coding studies — may conflate wanting and liking because subjects do not reliably distinguish them introspectively. Wanting has motivational valence (approach vs. avoidance) but, on Berridge's account, not hedonic valence: the two dimensions are qualitatively distinct, not merely quantitatively different.

## Liking, disliking, and disgust

The negative counterpart of liking is **disliking**, expressed in rodents and human infants as aversive orofacial reactions (gapes, headshakes). This overlaps with the facial signature of disgust (Ekman's basic-emotion category), and Rozin & Fallon (1987)<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup> argue that core gustatory rejection — the Berridge-type disliking reaction — is the evolutionary precursor of culturally elaborated moral disgust. Steiner et al. (2001)<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> documented that newborns and even anencephalic infants produce these reactions to bitter tastants, demonstrating their sub-cortical origin.

The disgust/disliking parallel is the clearest intersection between Berridge's framework and Ekman-style emotion classification. For positive affect, the mapping is less clean: Berridge's liking reactions (tongue protrusions) do not correspond to Ekman's happiness expression (the Duchenne smile), and the two are produced by different motor systems serving different functions.

## Operationalisation

The distinction between wanting and liking has been operationalised across several paradigms:

| Paradigm | Liking measure | Wanting measure | Notes |
|---|---|---|---|
| Taste reactivity <sup><a name="cite_ref-3_1" href="#cite_note-3">[3]</a></sup> | Orofacial positive reactions | Not measured directly | Gold standard for objective liking in rodents |
| Progressive ratio / breakpoint | Not measured | Highest ratio animal will work at | Pure wanting measure |
| Pavlovian-Instrumental Transfer (PIT) | Not measured | Cue-driven enhancement of instrumental responding | General PIT is cross-modal wanting transfer |
| Leeds Food Preference Questionnaire (LFPQ) <sup><a name="cite_ref-13_0" href="#cite_note-13">[13]</a></sup><sup><a name="cite_ref-14_0" href="#cite_note-14">[14]</a></sup> | Explicit pleasantness rating per food | Explicit wanting rating + implicit RT forced-choice | Best-developed human dissociation paradigm |
| VAS ratings (many labs) | "How pleasant?" | "How much do you want?" | Simple but explicit ratings correlate r > 0.6 |
| Cue-induced craving (drug research) | Pleasantness/euphoria rating | Self-administration breakpoint, craving rating | One of the most robust human dissociations |

The LFPQ is notable for including an **implicit wanting** measure: in a forced-choice paradigm where pairs of food images are presented rapidly, the reaction-time-based choices are treated as closer to incentive salience than the explicit wanting ratings.<sup><a name="cite_ref-13_1" href="#cite_note-13">[13]</a></sup><sup><a name="cite_ref-14_1" href="#cite_note-14">[14]</a></sup> Explicit liking and implicit wanting can dissociate — for example in anorexia nervosa, implicit wanting shifts while explicit liking is less affected.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup>

## Relation to common-currency debates in neuroeconomics

Neuroeconomics has long debated whether the brain represents reward on a single shared "common currency" — a cardinal scale against which dissimilar goods can be compared. This debate intersects with the wanting/liking distinction in several ways.

Most neuroeconomic work uses the term "value" without distinguishing wanting from liking. A value signal in vmPFC or striatum may be tracking wanting, liking, expected utility, or some weighted combination, and these are not equivalent. The conflation is particularly problematic given the wanting/liking dissociation: if the two components are independently modulated, a unitary "value signal" capturing both requires an empirical defence that is rarely provided.

One can ask distinct common-currency questions about each component separately:

- **Within liking**: do hedonic hotspots use a common scale across sensory modalities? Mostly untested; gustatory liking is well-characterised but hotspot work across other modalities (touch, music, aesthetics) remains incomplete.
- **Within wanting**: does incentive salience generalise across reward categories? Evidence here is stronger — general PIT shows that a cue paired with one reward can enhance responding for a different reward, suggesting wanting operates as something closer to a domain-general scalarisation over multiple inputs.
- **Across wanting and liking**: can a single common currency span both? This is the most questionable claim. The two are qualitatively different in kind — one a hedonic primitive, the other a motivational signal — and asking for a common scale between them may be a category error.

The term **preference** is sometimes used as a deliberately neutral alternative, agnostic as to whether the relevant component is liking, wanting, or some composite. In technical animal behaviour, however, "preference" often reduces to a wanting measure (e.g., conditioned place preference tracks approach behaviour, not hedonic reaction). Caution is warranted when the word appears without further specification.

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Berridge, K. C., & Robinson, T. E. (2003). Parsing reward. *Trends in Neurosciences*, 26(9), 507–513.

2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2_0)* *[b](#cite_ref-2_1)* *[c](#cite_ref-2_2)*</sup> Berridge, K. C., & Kringelbach, M. L. (2015). Pleasure systems in the brain. *Neuron*, 86(3), 646–664.

3. <a name="cite_note-3">^</a> <sup>*[a](#cite_ref-3_0)* *[b](#cite_ref-3_1)*</sup> Grill, H. J., & Norgren, R. (1978). The taste reactivity test. *Brain Research*, 143(2), 263–279.

4. <a name="cite_note-4" href="#cite_ref-4">^</a> Wyvell, C. L., & Berridge, K. C. (2000). Intra-accumbens amphetamine increases the conditioned incentive salience of sucrose reward. *Journal of Neuroscience*, 20(21), 8122–8130.

5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5_0)* *[b](#cite_ref-5_1)*</sup> Robinson, M. J. F., & Berridge, K. C. (2013). Instant transformation of learned repulsion into motivational "wanting." *Current Biology*, 23(4), 282–289.

6. <a name="cite_note-6">^</a> <sup>*[a](#cite_ref-6_0)* *[b](#cite_ref-6_1)*</sup> Tindell, A. J., Smith, K. S., Berridge, K. C., & Aldridge, J. W. (2009). Dynamic computation of incentive salience: "Wanting" what was never "liked." *Journal of Neuroscience*, 29(39), 12220–12228.

7. <a name="cite_note-7" href="#cite_ref-7">^</a> Berridge, K. C. (1991). Modulation of taste affect by hunger, caloric satiety, and sensory-specific satiety in the rat. *Appetite*, 16(2), 103–120.

8. <a name="cite_note-8" href="#cite_ref-8">^</a> Cabanac, M. (1971). Physiological role of pleasure. *Science*, 173, 1103–1107.

9. <a name="cite_note-9">^</a> <sup>*[a](#cite_ref-9_0)* *[b](#cite_ref-9_1)*</sup> Dayan, P., & Berridge, K. C. (2014). Model-based and model-free Pavlovian reward learning: revaluation, revision, and revelation. *Cognitive, Affective, & Behavioral Neuroscience*, 14(2), 473–492.

10. <a name="cite_note-10" href="#cite_ref-10">^</a> Zhang, J., Berridge, K. C., Tindell, A. J., Smith, K. S., & Aldridge, J. W. (2009). A neural computational model of incentive salience. *PLoS Computational Biology*, 5(7), e1000437.

11. <a name="cite_note-11" href="#cite_ref-11">^</a> Rozin, P., & Fallon, A. E. (1987). A perspective on disgust. *Psychological Review*, 94(1), 23–41.

12. <a name="cite_note-12" href="#cite_ref-12">^</a> Steiner, J. E., Glaser, D., Hawilo, M. E., & Berridge, K. C. (2001). Comparative expression of hedonic impact: affective reactions to taste by human infants and other primates. *Neuroscience & Biobehavioral Reviews*, 25(1), 53–74.

13. <a name="cite_note-13">^</a> <sup>*[a](#cite_ref-13_0)* *[b](#cite_ref-13_1)*</sup> Finlayson, G., King, N., & Blundell, J. E. (2007). Is it possible to dissociate "liking" and "wanting" for foods in humans? *Physiology & Behavior*, 90(1), 36–42.

14. <a name="cite_note-14">^</a> <sup>*[a](#cite_ref-14_0)* *[b](#cite_ref-14_1)*</sup> Finlayson, G., King, N., & Blundell, J. (2008). The role of implicit wanting in relation to explicit liking and wanting for food. *Appetite*, 50(1), 120–127.

15. <a name="cite_note-15" href="#cite_ref-15">^</a> Cowdrey, F. A., Park, R. J., Harmer, C. J., & McCabe, C. (2013). Liking compared with wanting for high- and low-calorie foods in anorexia nervosa. *American Journal of Clinical Nutrition*, 97(3), 463–470.
