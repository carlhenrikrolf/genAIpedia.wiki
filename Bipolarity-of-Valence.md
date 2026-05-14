# Bipolarity of Valence

The **bipolarity of valence** concerns whether hedonic experience — the dimension running from displeasure through neutrality to pleasure — is best described as a single bipolar axis or as two independent unipolar systems. This question has implications for the mathematical structure appropriate for modelling affective experience and connects to broader issues in the measurement theory of psychological magnitudes.

## The bipolar model

The bipolar model, associated primarily with Russell's circumplex model of affect, treats valence as a single dimension ranging from maximally negative (extreme displeasure) through a neutral midpoint to maximally positive (extreme pleasure).<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> In this framework, positive and negative affect are opposite poles of one continuum, and an increase in one entails a decrease in the other.

Factor-analytic studies of self-reported affect consistently find that pleasantness and unpleasantness ratings are strongly inversely correlated, supporting a single bipolar dimension.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> Russell and Carroll argued that when measurement artefacts (such as acquiescence bias and independent error variance) are controlled for, the inverse relationship between positive and negative affect becomes very strong, supporting bipolarity.<sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup>

Algebraically, the bipolar model corresponds to an **ordered abelian group** $(\mathbb{R}, +, 0, \leq)$: valence values can be added (experiences combine), the ordering captures "better than" and "worse than," and the identity element $0$ represents hedonic neutrality. This structure implies that for every positive experience $a > 0$, there exists a negative experience $-a < 0$ of exactly equal and opposite magnitude — that is, pleasure and pain are perfectly symmetric across the neutral point.

## The bivariate model

The bivariate model, proposed by Cacioppo and Berntson, treats positive and negative affect as two **separate unipolar dimensions** that can vary independently.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> In this framework, an individual can simultaneously experience high levels of both positive and negative affect (as in mixed emotions such as bittersweet nostalgia, or the experience of a bittersweet taste), or low levels of both (apathy or emotional blunting).

Cacioppo and Berntson proposed the **evaluative space model**, in which positive and negative evaluative processes have partially independent neural substrates and can be co-activated. The two systems interact through **reciprocal inhibition** — activation of one tends to suppress the other — but this inhibition is not complete, allowing intermediate states of co-activation.<sup><a name="cite_ref-3_1" href="#cite_note-3">[3]</a></sup>

Algebraically, the bivariate model corresponds to a product of two pointed ordered monoids: $(\mathbb{R}_{\geq 0}, +, 0, \leq) \times (\mathbb{R}_{\geq 0}, +, 0, \leq)$. The first component represents positive affect intensity (from zero to unbounded positive), and the second represents negative affect intensity (likewise). There is no single neutral point; instead, neutrality corresponds to the origin $(0, 0)$ of the product space. This structure does not impose symmetry between positive and negative affect — the two dimensions can have different ranges, different sensitivity profiles, and different combination rules.<sup><a name="cite_ref-3_2" href="#cite_note-3">[3]</a></sup>

## Empirical considerations

### Evidence for bipolarity

Self-report measures of momentary affect typically show strong negative correlations between positive and negative affect ratings, especially when measured with bipolar scales.<sup><a name="cite_ref-2_2" href="#cite_note-2">[2]</a></sup> Facial electromyography (EMG) studies show that the zygomaticus major (smiling) and corrugator supercilii (frowning) muscles are reciprocally activated by pleasant and unpleasant stimuli, consistent with a single bipolar dimension at the level of motor output.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup>

### Evidence against strict bipolarity

Studies of mixed emotions suggest that positive and negative affect can co-occur, particularly in complex or ambivalent situations.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup> Neuroimaging studies have identified partially distinct neural circuits for positive and negative affect processing, consistent with partial independence.<sup><a name="cite_ref-3_3" href="#cite_note-3">[3]</a></sup>

### Psychophysical measurement across the zero

A notable gap in the empirical literature is the absence of systematic psychophysical scaling experiments that directly compare positive and negative hedonic magnitudes. Cross-modality matching — the Stevensian method of adjusting a stimulus in one modality to match the perceived intensity of a stimulus in another — has been extensively applied to match intensities of different aversive stimuli (loudness, vibration, electric shock) and to match intensities within the positive domain, but matching across the hedonic zero (e.g., "adjust this pleasant warmth until it feels as good as this pain feels bad") does not appear to be an established experimental paradigm.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup>

This gap is itself informative: if positive and negative hedonic magnitudes were straightforwardly commensurable (as the bipolar group model implies), such cross-zero matching should be no more difficult than same-sign cross-modality matching. The absence of the paradigm may reflect a tacit recognition that the two sides of valence do not share a common metric.

## Sensory analogues

The bipolarity question arises in sensory domains as well, providing useful analogues:

### Temperature

Warmth and cold are mediated by separate receptor systems (C-fibres for warmth, Aδ-fibres for cold) with reciprocal inhibition at the spinal level.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> The **thermal grill illusion** — in which interlaced warm and cool bars produce a burning painful sensation rather than a neutral temperature percept — demonstrates that warmth and cold do not simply cancel. This favours treating warmth and cold as two separate unipolar dimensions (the bivariate model) rather than as poles of a single bipolar axis.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup>

### Loudness and auditory pain

Normal hearing and auditory nociception are mediated by separate neural populations: Type I cochlear afferents carry loudness information, while Type II afferents function as a cochlear nociceptive system activated only at damaging sound levels.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> At high intensities, loudness and auditory pain co-occur as separable experiences, consistent with a product structure rather than a single bipolar dimension.

## Algebraic implications

The choice between bipolar and bivariate models has direct consequences for the algebraic structure appropriate for valence:

| Property | Bipolar (ordered group) | Bivariate (product of monoids) |
|---|---|---|
| Neutral point | Single zero $0$ | Origin $(0, 0)$ |
| Symmetry | $-a$ exists for every $a$ | No required symmetry |
| Cancellation | $a + (-a) = 0$ | No cross-dimensional cancellation |
| Mixed states | Impossible (forced to net sign) | Possible (co-activation) |
| Cross-zero comparison | Meaningful | Not directly meaningful |

An intermediate possibility is that the positive and negative cones of valence share an algebraic identity element (the neutral point) but do not satisfy the full group axiom $a + (-a) = 0$. This would amount to two ordered monoids joined at their shared identity, without a connecting axiom guaranteeing exact cancellation — preserving the neutral point of bipolarity without imposing the symmetry.

## See also

- [Affect](https://en.wikipedia.org/wiki/Affect_(psychology)) (Wikipedia)
- [Circumplex model of emotion](https://en.wikipedia.org/wiki/Circumplex_model_of_emotion) (Wikipedia)
- [Ordered Algebraic Structures in Measurement Theory](Ordered-Algebraic-Structures-in-Measurement-Theory.md)
- [Psychophysical Scaling](Psychophysical-Scaling.md)

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Russell, J.A. (1980). A Circumplex Model of Affect. *Journal of Personality and Social Psychology*, 39(6), 1161–1178.
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2)* *[b](#cite_ref-2_1)* *[c](#cite_ref-2_2)*</sup> Russell, J.A. & Carroll, J.M. (1999). On the Bipolarity of Positive and Negative Affect. *Psychological Bulletin*, 125(1), 3–30.
3. <a name="cite_note-3">^</a> <sup>*[a](#cite_ref-3)* *[b](#cite_ref-3_1)* *[c](#cite_ref-3_2)* *[d](#cite_ref-3_3)*</sup> Cacioppo, J.T. & Berntson, G.G. (1994). Relationship Between Attitudes and Evaluative Space: A Critical Review, with Emphasis on the Separability of Positive and Negative Substrates. *Psychological Bulletin*, 115(3), 401–423.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Larsen, J.T., Norris, C.J. & Cacioppo, J.T. (2003). Effects of Positive and Negative Affect on Electromyographic Activity Over Zygomaticus Major and Corrugator Supercilii. *Psychophysiology*, 40(5), 776–785.
5. <a name="cite_note-5" href="#cite_ref-5">^</a> Larsen, J.T. & McGraw, A.P. (2011). Further Evidence for Mixed Emotions. *Journal of Personality and Social Psychology*, 100(2), 274–280.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Stevens, S.S. (1959). Cross-Modality Validation of Subjective Scales for Loudness, Vibration, and Electric Shock. *Journal of Experimental Psychology*, 57, 201–209.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Craig, A.D. & Bushnell, M.C. (1994). The Thermal Grill Illusion: Unmasking the Burn of Cold Pain. *Science*, 265(5169), 252–255.
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Bouhassira, D., Kern, D., Rouaud, J., Pelle-Lancien, E. & Morain, F. (2005). Investigation of the Paradoxical Painful Sensation ("Illusion of Pain") Produced by a Thermal Grill. *Pain*, 114(1–2), 160–167.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Flores, E.N., Duggan, A., Madathany, T., Bhatt, A.K., van de Steeg, W.G., Bhesania, R.D., ... & García-Añoveros, J. (2015). A Non-Canonical Pathway from Cochlea to Brain Signals Tissue-Damaging Noise. *Current Biology*, 25(5), 606–612.
