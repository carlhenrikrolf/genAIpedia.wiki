**Psychophysical pain scales** are scales of pain magnitude whose units are defined through the relation between controlled noxious stimuli and the judgements those stimuli elicit, rather than through the verbal or numerical anchors of a rating form. The prototype is the **dol scale**, constructed in 1947 by James D. Hardy, Harold G. Wolff and Helen Goodell at Cornell University by counting just noticeable differences (JNDs) in radiant-heat pain.<sup><a name="cite_ref-1_0" href="#cite_note-1">[1]</a></sup> It remains the only pain scale built by integrating discrimination thresholds in the manner of Gustav Fechner. Later stimulus-referenced methods include magnitude estimation, ratio-validated visual analogue scales, signal detection analyses, quantitative sensory testing (QST), and the matching of clinical pain to a calibrated electrical stimulus. Clinical practice today relies almost entirely on stimulus-free self-report instruments such as the numerical rating scale (NRS) and the visual analogue scale (VAS), which are described in [[Psychophysics of Pain]]. Stimulus-referenced measures survive mainly in research, in neuropathic-pain diagnostics, and in a small number of clinical devices.

## Scope and terminology

All pain measures discussed here rest on a person's report; none measures pain independently of the subject's judgement. What distinguishes a psychophysical scale from a clinical rating scale is that its unit is tied to a controlled physical quantity—radiant intensity, temperature, force or current—whose relation to the report is itself measured. A clinical NRS, by contrast, asks a patient to place endogenous pain between "no pain" and "worst pain imaginable" without any physical reference.

Stimulus-referenced pain measures differ in the type of output they deliver, and the difference constrains what can be inferred from them:

| Output type | Definition | Examples |
|---|---|---|
| Suprathreshold scale | Assigns magnitudes across a range of painful intensities | Dol scale; magnitude estimation; PainVision "pain degree" |
| Threshold | A single stimulus value at which a response criterion is met, estimated from many binary or forced-choice trials | Heat and pressure pain thresholds in QST; difference thresholds (JNDs) |
| Binary classification | A yes/no outcome per test site or per patient | Tender-point examination; pain evoked or not by direct cortical stimulation |

A JND is itself a threshold: the stimulus increment that is detected at a criterion rate. The distinctive step taken by the dol scale was to convert a series of such thresholds into a suprathreshold scale by counting them. No measure in current clinical use takes that step.

## The dol scale

### Threshold dolorimetry

In 1940 Hardy, Wolff and Goodell described a method for measuring the cutaneous pain threshold with radiant heat: light from a projection lamp was focused on a small area of skin blackened to absorb it, and the radiant intensity at which a brief exposure first produced pain was recorded.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> The same group used the method to measure the elevation of the threshold by opiates<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup> and reported that the threshold was remarkably uniform across individuals.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> The apparatus became known as the Hardy–Wolff–Goodell dolorimeter. Its history as an instrument, including later pressure and electrical devices, is summarised in Dolorimeter ([Wikipedia](https://en.wikipedia.org/wiki/Dolorimeter)); that article mentions the scale only in passing.

### Construction

In 1947 the group extended the method above threshold.<sup><a name="cite_ref-1_1" href="#cite_note-1">[1]</a></sup> Using 3-second exposures, they measured the increment in radiant intensity needed for a just noticeable increase in pain at successive levels, from the pain threshold up to a "ceiling" beyond which additional radiation produced no further increase in pain. They counted about 21 JNDs over this range.<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup> The unit, the **dol** (from Latin *dolor*, pain), was chosen arbitrarily as two JNDs, giving a scale of roughly ten dols; one dol was also described as approximately one-tenth of the ceiling pain.<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup> The zero of the scale was the pain threshold, placed for the forehead at 220 mcal·s⁻¹·cm⁻².<sup><a name="cite_ref-6_0" href="#cite_note-6">[6]</a></sup>

### Fechnerian logic

Let $\Delta\phi(\phi)$ denote the JND at irradiance $\phi$, and $\phi_0$ the pain threshold. If every JND corresponds to the same subjective increment—Fechner's assumption—then pain measured in JNDs is

```math
N(\phi) = \int_{\phi_0}^{\phi} \frac{dx}{\Delta\phi(x)}, \qquad D(\phi) = \tfrac{1}{2}\,N(\phi),
```

where $D$ is pain in dols. If [Weber's law](https://en.wikipedia.org/wiki/Weber%E2%80%93Fechner_law) holds with Weber fraction $c$, so that each JND multiplies the stimulus by $1+c$, the count becomes logarithmic:

$$N(\phi) = \frac{\ln(\phi/\phi_0)}{\ln(1+c)}.$$

As an illustrative example with hypothetical numbers, a constant Weber fraction of 5% would place $\ln 2/\ln 1.05 \approx 14$ JNDs, or about 7 dols, between threshold and twice the threshold intensity. Hardy and colleagues reported instead that the stimulus increment needed for a one-dol change grew with stimulus intensity,<sup><a name="cite_ref-5_2" href="#cite_note-5">[5]</a></sup> so the count is not tied to any particular functional form; what the construction requires is only the equal-step assumption. Whether $D$ measures pain magnitude, rather than merely indexing discriminability, therefore depends on testing that assumption against scales obtained by other methods. In measurement-theoretic terms, a structure built from JNDs is a [[Semiorder]]; the general question of when such structures support interval or ratio scales is discussed in [[Psychophysical Scaling]] and [[Algebraic Psychophysics]].

### Internal check by fractionation (1948)

In a follow-up paper Hardy, Wolff and Goodell asked whether the sum of two JNDs represents the same difference in pain everywhere on the scale; whether pain in dols is "associative", in the sense that a four-dol pain is twice as intense as a two-dol pain; and whether the scale is representative of pain more generally.<sup><a name="cite_ref-5_3" href="#cite_note-5">[5]</a></sup> They obtained fractionation judgements from two sources: 70 medical students who judged pains as fractions of a standard 8-dol pain, and three observers who estimated pains as fractions of the most intense pain they could remember.<sup><a name="cite_ref-6_1" href="#cite_note-6">[6]</a></sup> They concluded that the scale obtained from fractional estimates coincides with the scale obtained by summing JNDs.<sup><a name="cite_ref-5_4" href="#cite_note-5">[5]</a></sup>

### Application to clinical pain (1949)

Hardy and Carl Javert used the dolorimeter to express labour pain in dols by having patients adjust the thermal stimulus until it matched the intensity of their contractions.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> The study is an early instance of matching endogenous clinical pain to a calibrated stimulus, a strategy later adopted by electrical devices (see [Matching to electrical stimulation](#matching-to-electrical-stimulation)). The programme was consolidated in the monograph *Pain Sensations and Reactions*.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup>

### Independent test by magnitude estimation (1968)

Eleanor R. Adair, Joseph C. Stevens and Lawrence E. Marks revisited the dol scale from within S. S. Stevens' programme of direct scaling, motivated by Stevens' finding that scales of integrated JNDs often fail to match ratio scales on prothetic continua such as loudness. They used a modified Hardy–Wolff–Goodell dolorimeter (100 W lamp, 1.1 cm aperture, 3-second exposures on blackened skin) in four magnitude-estimation experiments on the forehead and forearm: two with large groups of mostly naive subjects (27 and 22) and two with small groups of practised subjects (3 and 10).<sup><a name="cite_ref-6_2" href="#cite_note-6">[6]</a></sup>

Their data were well fitted by a power law measured from threshold,

```math
\psi = k\,(\phi - \phi_0)^{\beta},
```

with exponents $\beta$ of 1.00, 1.03, 1.00 and 1.09 in the four experiments. The threshold $\phi_0$ was treated as a free parameter and chosen to maximise linearity in log–log coordinates; plotted against raw irradiance, the same data were concave downward. Fitted values of $\phi_0$ (160–181 mcal·s⁻¹·cm⁻²) were close to thresholds measured independently with a Békésy staircase (about 170) and within the range reported in the literature (182–228). Individual exponents in one experiment ranged from 0.53 to 1.95 with a mean of 1.01, a larger spread than typical for other modalities.<sup><a name="cite_ref-6_3" href="#cite_note-6">[6]</a></sup>

The central result concerned the dol scale itself. In contrast to the general pattern Stevens had reported for prothetic continua, Adair and colleagues found a first-order (approximately linear) agreement between magnitude estimates and the scale of integrated JNDs from threshold up to about 6 dols, the highest intensity they tested; above that level the JND scale appeared to depart from the estimates.<sup><a name="cite_ref-6_4" href="#cite_note-6">[6]</a></sup> They also refitted Hardy's 1948 fractionation data with $\phi_0$ free and obtained $\phi_0 = 192$ and $\beta = 1.07$, close to their own results, suggesting that the dol scale's zero of 220 was set too high.<sup><a name="cite_ref-6_5" href="#cite_note-6">[6]</a></sup> Much of the variation in published thresholds was attributed to skin temperature (a 1 °C rise in skin temperature lowering the threshold from about 220 to about 200), to the criterion adopted (pricking versus burning pain), and to practice, which raised thresholds by about 20 units.<sup><a name="cite_ref-6_6" href="#cite_note-6">[6]</a></sup>

The study supports the internal consistency of the dol scale over its lower range, from an independent laboratory using largely naive subjects. Its limitations are equally clear. The range stops at 6 dols; $\phi_0$ is fitted rather than fixed, so with six to eight stimulus levels and three free parameters the power-law form is weakly constrained; and an exponent near 1 is the special case in which a JND count and a linear magnitude scale can coincide. Under Fechner's assumption, a linear relation between $\psi$ and $D$ implies that $\Delta\phi$ is approximately constant over that range—a consequence of the formalism above rather than a result reported by the authors. Finally, the study measured pain intensity, not unpleasantness.

## Decline of threshold dolorimetry

### Analgesic assays

Through the 1940s threshold dolorimetry was used to assay analgesics, on the premise that effective drugs raise the pain threshold. Several groups failed to reproduce threshold effects reported by Hardy, Wolff and Goodell; Sonnenschein and Ivy, for example, reported that oral antipyretic drugs did not alter normal human pain thresholds.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> Denton and Henry K. Beecher proposed instead to evaluate analgesics by the relief they produced in postoperative patients.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup>

These replication failures concerned threshold elevation by drugs, not the shape of the suprathreshold dol scale. The two claims are logically independent: a scale can be internally consistent while the threshold assay built on the same instrument fails to transfer across laboratories, and the 1968 study tested only the former.

### Beecher and the clinical trial

Beecher's wartime observations of severely wounded soldiers, many of whom reported little pain and did not ask for analgesia, suggested that the significance of an injury shapes the pain it produces.<sup><a name="cite_ref-11_0" href="#cite_note-11">[11]</a></sup> In a long 1957 review he argued that experimentally induced pain is a poor model of pathological pain and that analgesics should be evaluated in patients, under controlled clinical-trial conditions.<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> See also Henry K. Beecher ([Wikipedia](https://en.wikipedia.org/wiki/Henry_K._Beecher)).

### Historiographical accounts

Two accounts of the dolorimeter's decline differ in emphasis.

The historian Noémi Tousignant argues that the failure to produce consistent results was real but does not by itself explain the abandonment.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> In her account, attempts to fix the method's diffusion problems turned into a debate about legitimate standardisation: critics held that only trained and informed subjects gave predictable responses, and read this as bias; Hardy and colleagues held that familiarisation protected subjects from distracting influences. A second argument held that laboratory pain differs in kind from the pain of illness and injury. Tousignant links the outcome to a shift during the 1940s in the funding and setting of analgesic research—through the Committee on Drug Addiction, federal agencies and pharmaceutical companies—towards anaesthetist-led clinical trials with large patient populations, randomisation and placebo control. By the early 1950s the main sources of funding for analgesic evaluation had moved to Beecher's clinical-trial methodology.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup>

Lance Nizami and Claire Barnes re-examined Hardy and colleagues' methods alongside Beecher's critiques and Tousignant's history. They conclude that Beecher rejected dolorimetry as irrelevant to clinical analgesia but did not discredit it as psychophysics, and note that the dol scale continues to be cited approvingly in the psychophysical literature.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup>

The positions are compatible on the facts—replication problems existed, and the scale's internal logic was never refuted—but differ on whether the episode counts as a scientific refutation or as a change in which question analgesic research was trying to answer. Beecher himself later co-authored the submaximum effort tourniquet technique, a laboratory pain method designed to be sensitive to morphine.<sup><a name="cite_ref-16_0" href="#cite_note-16">[16]</a></sup>

### What was and was not replicated

The 1968 study compared new magnitude estimates with Hardy's published dol curve; it did not re-measure the JND series. No independent recount of the JNDs between pain threshold and ceiling was located in preparing this article, so the figure of about 21 JNDs rests on the original laboratory. The statement in Dolorimeter ([Wikipedia](https://en.wikipedia.org/wiki/Dolorimeter)) that the results could not be reproduced draws on Tousignant's work, which concerns the dolorimeter as an analgesic assay rather than the dol scale as such.

## Later stimulus-referenced methods

### Ratio scaling

Ratio-scaling methods replaced the counting of discriminations with direct judgements of magnitude. Donald Price and colleagues obtained separate visual analogue ratings of sensory intensity and of unpleasantness for contact heat (43–51 °C) applied to the forearm. Both followed power functions, with exponents of 2.1 for intensity and 3.8 for unpleasantness; the functions predicted subjects' ratio judgements between pairs of temperatures, and chronic pain patients' VAS ratings and temperature matches to their clinical pain were mutually consistent.<sup><a name="cite_ref-17_0" href="#cite_note-17">[17]</a></sup> A later comparison found that mechanical VAS ratings predicted temperatures judged twice as intense as a standard, whereas simple numerical ratings did not.<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup> These exponents are not directly comparable with the radiant-heat exponent near 1 because stimulus metric (contact temperature versus irradiance above threshold) and response method differ. Wolfgang Ellermeier and colleagues compared magnitude estimation with category partitioning for painful pressure and found that both methods tracked shifts in absolute stimulus level between sessions.<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> Ratio scales of verbal pain descriptors, built by cross-modality matching, are covered in [[Psychophysics of Pain]] and [[Cross Modality Matching]].

### Signal detection theory

From the 1970s, signal detection theory was used to separate a person's ability to discriminate noxious stimuli (sensitivity, $d'$) from their willingness to call a stimulus painful (criterion).<sup><a name="cite_ref-20" href="#cite_note-20">[20]</a></sup> The target of this critique was primarily the yes/no pain-threshold report used in analgesic assays, where a drug or placebo could shift the criterion without changing sensitivity. Gary Rollman reviewed the approach critically, questioning in particular what $d'$ measures when applied to pain;<sup><a name="cite_ref-21" href="#cite_note-21">[21]</a></sup> C. Richard Chapman replied in its defence.<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup> A JND measured by forced choice is itself a detection-theoretic quantity, so signal detection theory refines rather than contradicts the discrimination tradition to which the dol scale belongs.

Later work connected discrimination and scaling within a single detection-theoretic framework: for noxious contact heat, scaling tasks yielded lower sensitivity estimates than discrimination tasks, attributed to additional judgement variance.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> Adaptive two-interval forced-choice procedures have also been used to measure difference thresholds for noxious heat directly; decreases from 45 °C were harder to detect than equal increases, but increases and decreases were detected equally well within a common temperature range.<sup><a name="cite_ref-24" href="#cite_note-24">[24]</a></sup>

## Contemporary clinical and diagnostic measures

### Quantitative sensory testing

Quantitative sensory testing applies standardised thermal and mechanical stimuli to characterise somatosensory function. The protocol of the German Research Network on Neuropathic Pain (DFNS) comprises 7 tests yielding 13 parameters, with reference values stratified by test site, sex and age and patient results expressed as z-scores.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup> Most parameters are thresholds (cold and warm detection, heat and cold pain, mechanical detection and pain, vibration detection, pressure pain); a minority, such as mechanical pain sensitivity and the wind-up ratio, are derived from numerical pain ratings. QST therefore characterises the sensitivity of the nervous system rather than the magnitude of a patient's ongoing pain. It has clinical utility in phenotyping: in a randomised, phenotype-stratified trial, oxcarbazepine relieved peripheral neuropathic pain more in patients with the "irritable nociceptor" phenotype defined by QST (number needed to treat 3.9) than in those without it (13).<sup><a name="cite_ref-26_0" href="#cite_note-26">[26]</a></sup>

### Pressure algometry and tender points

Pressure algometers measure the pressure at which pain begins, a threshold. The 1990 American College of Rheumatology classification criteria for fibromyalgia combined widespread pain with tenderness at 11 or more of 18 specified sites under pressure of about 4 kg, a binary test per site summed to a count with a binary cut-off; the combination had a sensitivity of 88.4% and a specificity of 81.1%.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> The 2010 preliminary diagnostic criteria dropped the tender-point examination in favour of a widespread pain index and a symptom severity scale, noting that about a quarter of patients diagnosed with fibromyalgia did not satisfy the 1990 criteria at the time of study.<sup><a name="cite_ref-28_0" href="#cite_note-28">[28]</a></sup> See Fibromyalgia ([Wikipedia](https://en.wikipedia.org/wiki/Fibromyalgia)).

### Matching to electrical stimulation

The PainVision PS-2100 device, used mainly in pain clinics in Japan, places a patient's clinical pain on a stimulus-referenced scale. An electrode on the forearm delivers a gradually increasing current; the patient first indicates the current perception threshold (CPT), then the pain-equivalent current (PEC) judged comparable in intensity to their own pain. The device reports

$$\text{pain degree} = 100 \times \frac{\text{PEC} - \text{CPT}}{\text{CPT}}.$$

The unit is formally a Weber-type ratio—the matched current's proportional excess over the detection threshold—obtained from a single matching judgement rather than from summed discriminations. In 89 patients with low back pain, pain degree correlated moderately with NRS and McGill Pain Questionnaire scores ($r_s \approx 0.40$), as did its change over four weeks.<sup><a name="cite_ref-29_0" href="#cite_note-29">[29]</a></sup> In a pilot study of 25 patients, test–retest reliability was high (ICC 0.967) and the measure correlated with the McGill Pain Questionnaire but not significantly with the VAS.<sup><a name="cite_ref-30_0" href="#cite_note-30">[30]</a></sup>

### Ischaemic tourniquet pain

The submaximum effort tourniquet technique induces ischaemic arm pain by exercise under an occluding cuff.<sup><a name="cite_ref-16_1" href="#cite_note-16">[16]</a></sup> Its outputs are times to reach verbally defined pain levels or tolerance, combining a continuous measure (time) with ordinal categories. It is used in experimental analgesic and placebo research rather than in clinical assessment.

### Direct cortical stimulation

Electrical stimulation of the posterior insula during presurgical evaluation of epilepsy can evoke painful sensations.<sup><a name="cite_ref-31" href="#cite_note-31">[31]</a></sup> In one series of 25 patients, 8 of 83 responses to insular stimulation (9.6%) were painful, all from the upper middle short gyrus.<sup><a name="cite_ref-32" href="#cite_note-32">[32]</a></sup> The outcome is binary per site and no pain scale has been built from it. Neuroimaging measures such as the Neurologic Pain Signature are discussed in [[Psychophysics of Pain]].

### Summary

| Measure | Trial format | Output | Suprathreshold scale? | Current use |
|---|---|---|---|---|
| Dol scale | Repeated discriminations | JNDs summed into dols | Yes, by integration | Historical |
| Magnitude estimation / ratio VAS | Direct magnitude judgements | Power-function scale | Yes | Research |
| Forced-choice difference thresholds | Two-alternative trials | One JND at one reference level | No | Research |
| QST | Mostly detection and pain thresholds | z-scored thresholds; some ratings | Mostly no | Specialist diagnostics, trials |
| Tender points | Painful or not per site | Count, then diagnostic cut-off | No | Dropped from 2010 criteria |
| PainVision | Detection threshold plus one match | Pain degree | Yes, by matching | Pain clinics, mainly Japan |
| Tourniquet technique | Time to verbal levels | Latencies | Partly | Experimental research |
| Cortical stimulation | Painful or not per site | Binary map | No | Epilepsy surgery mapping |

## Timeline

```mermaid
timeline
    title Psychophysical pain scales
    1940 : Radiant-heat threshold dolorimetry
    1947 : Dol scale built from JNDs
    1948 : Fractionation check of dol scale
    1949 : Labour pain matched in dols : Analgesic threshold assays fail to replicate
    1957 : Beecher review favours clinical trials
    1966 : Submaximum effort tourniquet technique
    1968 : Adair, Stevens and Marks find dol scale linear in estimates up to 6 dols
    1974-1977 : Signal detection debate
    1983 : Ratio-scaled VAS separates intensity and unpleasantness
    1990 : Tender-point criteria for fibromyalgia
    2006 : DFNS QST protocol and reference values
    2010 : Tender points dropped from diagnosis
    2014 : QST phenotype predicts drug response : PainVision validation studies
```

## Assessment

### Stimulus anchoring in clinical practice

The near absence of stimulus-referenced scales from clinical practice has been explained in several ways, and the explanations are contested.

Arguments for stimulus anchoring include the following. Ratings such as the NRS lack a physical reference, so the same number may denote different experiences in different people; matching to a controlled stimulus offers a common physical scale. QST phenotypes can predict which patients respond to a drug, information that self-reported intensity alone does not provide.<sup><a name="cite_ref-26_1" href="#cite_note-26">[26]</a></sup> Matching-based measures can be highly reliable on retest.<sup><a name="cite_ref-30_1" href="#cite_note-30">[30]</a></sup>

Arguments against include the following. Matching is itself a subjective judgement, so it adds a second source of variance rather than removing subjectivity, and individual differences in sensitivity to the reference stimulus enter the result. Agreement with self-report is moderate at best.<sup><a name="cite_ref-29_1" href="#cite_note-29">[29]</a></sup> Stimulus-based diagnostic criteria can also misclassify: the tender-point criterion missed about a quarter of clinically diagnosed fibromyalgia patients.<sup><a name="cite_ref-28_1" href="#cite_note-28">[28]</a></sup> Beecher's argument that the significance of an injury shapes pain implies that a laboratory stimulus may not capture what analgesics act on in patients.<sup><a name="cite_ref-11_1" href="#cite_note-11">[11]</a></sup> Equipment, time and trained personnel add further cost.

A rating-scale analogue of the JND survives in the **minimum clinically significant difference**. In an emergency-department study it was 1.3 points on the NRS and 1.4 on the VAS, defined by the mean change associated with patients' reports that their pain was "a little less" or "a little more".<sup><a name="cite_ref-33" href="#cite_note-33">[33]</a></sup> Unlike a JND, it is defined on a rating scale rather than on a physical stimulus, and by a verbal report of change rather than by discrimination performance.

### Multidimensionality

Ronald Melzack and Kenneth Casey proposed that pain comprises sensory-discriminative, motivational-affective and cognitive-evaluative dimensions.<sup><a name="cite_ref-34" href="#cite_note-34">[34]</a></sup> The dol scale, like most stimulus-referenced measures, addresses sensory intensity only. Ratio scaling has shown that unpleasantness grows faster than intensity for the same stimulus,<sup><a name="cite_ref-17_1" href="#cite_note-17">[17]</a></sup> so a scale of intensity need not be informative about the affective dimension. The separation of the two dimensions, and pharmacological dissociations between them, are covered in [[Psychophysics of Pain]].

## Open questions

- **Replication of the JND count.** The number of JNDs between pain threshold and ceiling, and their spacing, have not been re-measured independently as far as could be determined.
- **A discrimination scale for unpleasantness.** No JND-based scale of pain unpleasantness was located. Building one would require stimuli or manipulations that change unpleasantness independently of intensity, since the two covary for a single stimulus.
- **The zero point.** In the 1968 study the zero of the scale, $\phi_0$, was identified by assuming a power-law form and choosing the value that best linearised the data; its agreement with independently measured thresholds is approximate and depends on criterion, practice and skin temperature.<sup><a name="cite_ref-6_7" href="#cite_note-6">[6]</a></sup> How far the zero can be identified without assuming a functional form is a question for [[Ordered Algebraic Structures in Measurement Theory]].
- **Axiomatic tests.** Hardy and colleagues' 1948 question whether a four-dol pain is twice a two-dol pain<sup><a name="cite_ref-5_5" href="#cite_note-5">[5]</a></sup> anticipates the ratio-scale conditions later formalised in axiomatic measurement theory. No test of such conditions (for example, commutativity or multiplicativity of ratio judgements) on pain stimuli was located; see [[Algebraic Psychophysics]].

## See also

- [[Psychophysics of Pain]]
- [[Psychophysical Scaling]]
- [[Cross Modality Matching]]
- [[Semiorder]]
- [[Algebraic Psychophysics]]
- [[Psychophysical Measurement of Subjective Wellbeing]]
- Just-noticeable difference ([Wikipedia](https://en.wikipedia.org/wiki/Just-noticeable_difference))
- Stevens's power law ([Wikipedia](https://en.wikipedia.org/wiki/Stevens%27s_power_law))
- Detection theory ([Wikipedia](https://en.wikipedia.org/wiki/Detection_theory))

## References

1. <a name="cite_note-1">^</a> <sup>*[a](#cite_ref-1_0)* *[b](#cite_ref-1_1)*</sup> Hardy, J. D., Wolff, H. G., & Goodell, H. (1947). Studies on pain: discrimination of differences in intensity of a pain stimulus as a basis of a scale of pain intensity. *Journal of Clinical Investigation*, 26(6), 1152–1158. [doi:10.1172/JCI101907](https://doi.org/10.1172/JCI101907)
2. <a name="cite_note-2" href="#cite_ref-2">^</a> Hardy, J. D., Wolff, H. G., & Goodell, H. (1940). Studies on pain: a new method for measuring pain threshold: observations on spatial summation of pain. *Journal of Clinical Investigation*, 19(4), 649–657. [doi:10.1172/JCI101168](https://doi.org/10.1172/JCI101168)
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Wolff, H. G., Hardy, J. D., & Goodell, H. (1940). Studies on pain: measurement of the effect of morphine, codeine, and other opiates on the pain threshold and an analysis of their relation to the pain experience. *Journal of Clinical Investigation*, 19(4), 659–680. [doi:10.1172/JCI101169](https://doi.org/10.1172/JCI101169)
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Schumacher, G. A., Goodell, H., Hardy, J. D., & Wolff, H. G. (1940). Uniformity of the pain threshold in man. *Science*, 92(2379), 110–112. [doi:10.1126/science.92.2379.110](https://doi.org/10.1126/science.92.2379.110)
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5_0)* *[b](#cite_ref-5_1)* *[c](#cite_ref-5_2)* *[d](#cite_ref-5_3)* *[e](#cite_ref-5_4)* *[f](#cite_ref-5_5)*</sup> Hardy, J. D., Wolff, H. G., & Goodell, H. (1948). Studies on pain: an investigation of some quantitative aspects of the dol scale of pain intensity. *Journal of Clinical Investigation*, 27(3 Pt 1), 380–386. [doi:10.1172/JCI101969](https://doi.org/10.1172/JCI101969)
6. <a name="cite_note-6">^</a> <sup>*[a](#cite_ref-6_0)* *[b](#cite_ref-6_1)* *[c](#cite_ref-6_2)* *[d](#cite_ref-6_3)* *[e](#cite_ref-6_4)* *[f](#cite_ref-6_5)* *[g](#cite_ref-6_6)* *[h](#cite_ref-6_7)*</sup> Adair, E. R., Stevens, J. C., & Marks, L. E. (1968). Thermally induced pain, the dol scale, and the psychophysical power law. *American Journal of Psychology*, 81(2), 147–164. [doi:10.2307/1421259](https://doi.org/10.2307/1421259)
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Hardy, J. D., & Javert, C. T. (1949). Studies on pain: measurements of pain intensity in childbirth. *Journal of Clinical Investigation*, 28(1), 153–162. [doi:10.1172/JCI102044](https://doi.org/10.1172/JCI102044)
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Hardy, J. D., Wolff, H. G., & Goodell, H. (1952). *Pain Sensations and Reactions*. Baltimore: Williams & Wilkins. *(Not consulted directly.)*
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Sonnenschein, R. R., & Ivy, A. C. (1949). Failure of oral antipyretic drugs to alter normal human pain thresholds. *Journal of Pharmacology and Experimental Therapeutics*, 97(3), 308–313. *(Abstract not available; cited from bibliographic record.)*
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Denton, J. E., & Beecher, H. K. (1949). Methods in the clinical evaluation of new analgesics. *Journal of the American Medical Association*, 141, 1051–1057. *(Not consulted directly; details from secondary citations.)*
11. <a name="cite_note-11">^</a> <sup>*[a](#cite_ref-11_0)* *[b](#cite_ref-11_1)*</sup> Beecher, H. K. (1946). Pain in men wounded in battle. *Annals of Surgery*, 123(1), 96–105. [PMC1803463](https://pmc.ncbi.nlm.nih.gov/articles/PMC1803463)
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Beecher, H. K. (1957). The measurement of pain: prototype for the quantitative study of subjective responses. *Pharmacological Reviews*, 9(1), 59–209. *(Not consulted directly.)*
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Tousignant, N. (2005). Displacing the dolorimeter: the fate of a pain measuring instrument in the era of therapeutic reform, U.S. 1940s–50s. Abstract, Anesthesia History Association meeting. [Archived copy](https://web.archive.org/web/http://www.anes.uab.edu/aneshist/AHA2005Tousignant.htm) *(Conference abstract.)*
14. <a name="cite_note-14" href="#cite_ref-14">^</a> Tousignant, N. (2011). The rise and fall of the dolorimeter: pain, analgesics, and the management of subjectivity in mid-twentieth-century United States. *Journal of the History of Medicine and Allied Sciences*, 66(2), 145–179. [doi:10.1093/jhmas/jrq024](https://doi.org/10.1093/jhmas/jrq024) *(Abstract consulted; full text not.)*
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Nizami, L., & Barnes, C. S. (2022). Discrediting the "discrediting" of psychophysics: H. K. Beecher versus the Hardy–Wolff–Goodell dolorimeter. In G. R. Patching (Ed.), *Fechner Day 2022: Proceedings of the 38th Annual Meeting of the International Society for Psychophysics* (pp. 94–99). [PhilArchive](https://philarchive.org/rec/NIZDTQ) *(Conference proceedings; abstract consulted.)*
16. <a name="cite_note-16">^</a> <sup>*[a](#cite_ref-16_0)* *[b](#cite_ref-16_1)*</sup> Smith, G. M., Egbert, L. D., Markowitz, R. A., Mosteller, F., & Beecher, H. K. (1966). An experimental pain method sensitive to morphine in man: the submaximum effort tourniquet technique. *Journal of Pharmacology and Experimental Therapeutics*, 154(2), 324–332.
17. <a name="cite_note-17">^</a> <sup>*[a](#cite_ref-17_0)* *[b](#cite_ref-17_1)*</sup> Price, D. D., McGrath, P. A., Rafii, A., & Buckingham, B. (1983). The validation of visual analogue scales as ratio scale measures for chronic and experimental pain. *Pain*, 17(1), 45–56. [doi:10.1016/0304-3959(83)90126-4](https://doi.org/10.1016/0304-3959(83)90126-4)
18. <a name="cite_note-18" href="#cite_ref-18">^</a> Price, D. D., Bush, F. M., Long, S., & Harkins, S. W. (1994). A comparison of pain measurement characteristics of mechanical visual analogue and simple numerical rating scales. *Pain*, 56(2), 217–226. [doi:10.1016/0304-3959(94)90097-3](https://doi.org/10.1016/0304-3959(94)90097-3)
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Ellermeier, W., Westphal, W., & Heidenfelder, M. (1991). On the "absoluteness" of category and magnitude scales of pain. *Perception & Psychophysics*, 49(2), 159–166. [doi:10.3758/BF03205035](https://doi.org/10.3758/BF03205035)
20. <a name="cite_note-20" href="#cite_ref-20">^</a> Clark, W. C. (1974). Pain sensitivity and the report of pain: an introduction to sensory decision theory. *Anesthesiology*, 40(3), 272–287. [doi:10.1097/00000542-197403000-00014](https://doi.org/10.1097/00000542-197403000-00014)
21. <a name="cite_note-21" href="#cite_ref-21">^</a> Rollman, G. B. (1977). Signal detection theory measurement of pain: a review and critique. *Pain*, 3(3), 187–211. [doi:10.1016/0304-3959(77)90002-1](https://doi.org/10.1016/0304-3959(77)90002-1)
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Chapman, C. R. (1977). Sensory decision theory methods in pain research: a reply to Rollman. *Pain*, 3(4), 295–305. *(Not consulted directly; bibliographic details from journal index.)*
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Tan, C.-W., Palmer, S. T., Martin, D. J., & Roche, P. A. (2007). Detection theory analysis of scaling and discrimination tasks: responses to noxious thermal stimuli. *Perception & Psychophysics*, 69(6), 994–1001. [doi:10.3758/BF03193937](https://doi.org/10.3758/BF03193937)
24. <a name="cite_note-24" href="#cite_ref-24">^</a> Beck, B., Gnanasampanthan, S., Iannetti, G. D., & Haggard, P. (2019). No temporal contrast enhancement of simple decreases in noxious heat. *Journal of Neurophysiology*, 121(5), 1778–1786. [doi:10.1152/jn.00335.2018](https://doi.org/10.1152/jn.00335.2018)
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Rolke, R., Baron, R., Maier, C., et al. (2006). Quantitative sensory testing in the German Research Network on Neuropathic Pain (DFNS): standardized protocol and reference values. *Pain*, 123(3), 231–243. [doi:10.1016/j.pain.2006.01.041](https://doi.org/10.1016/j.pain.2006.01.041)
26. <a name="cite_note-26">^</a> <sup>*[a](#cite_ref-26_0)* *[b](#cite_ref-26_1)*</sup> Demant, D. T., Lund, K., Vollert, J., Maier, C., Segerdahl, M., Finnerup, N. B., Jensen, T. S., & Sindrup, S. H. (2014). The effect of oxcarbazepine in peripheral neuropathic pain depends on pain phenotype: a randomised, double-blind, placebo-controlled phenotype-stratified study. *Pain*, 155(11), 2263–2273. [doi:10.1016/j.pain.2014.08.014](https://doi.org/10.1016/j.pain.2014.08.014)
27. <a name="cite_note-27" href="#cite_ref-27">^</a> Wolfe, F., Smythe, H. A., Yunus, M. B., et al. (1990). The American College of Rheumatology 1990 criteria for the classification of fibromyalgia: report of the Multicenter Criteria Committee. *Arthritis & Rheumatism*, 33(2), 160–172. [doi:10.1002/art.1780330203](https://doi.org/10.1002/art.1780330203)
28. <a name="cite_note-28">^</a> <sup>*[a](#cite_ref-28_0)* *[b](#cite_ref-28_1)*</sup> Wolfe, F., Clauw, D. J., Fitzcharles, M.-A., et al. (2010). The American College of Rheumatology preliminary diagnostic criteria for fibromyalgia and measurement of symptom severity. *Arthritis Care & Research*, 62(5), 600–610. [doi:10.1002/acr.20140](https://doi.org/10.1002/acr.20140)
29. <a name="cite_note-29">^</a> <sup>*[a](#cite_ref-29_0)* *[b](#cite_ref-29_1)*</sup> Ohtori, S., Kawaguchi, H., Takebayashi, T., et al. (2014). PainVision apparatus is effective for assessing low back pain. *Asian Spine Journal*, 8(6), 793–798. [doi:10.4184/asj.2014.8.6.793](https://doi.org/10.4184/asj.2014.8.6.793)
30. <a name="cite_note-30">^</a> <sup>*[a](#cite_ref-30_0)* *[b](#cite_ref-30_1)*</sup> Kim, J., Lee, K. S., Kong, S. W., et al. (2014). Correlations between electrically quantified pain degree, subjectively assessed visual analogue scale, and the McGill Pain Questionnaire: a pilot study. *Annals of Rehabilitation Medicine*, 38(5), 665–672. [doi:10.5535/arm.2014.38.5.665](https://doi.org/10.5535/arm.2014.38.5.665)
31. <a name="cite_note-31" href="#cite_ref-31">^</a> Ostrowsky, K., Magnin, M., Ryvlin, P., Isnard, J., Guenot, M., & Mauguière, F. (2002). Representation of pain and somatic sensation in the human insula: a study of responses to direct electrical cortical stimulation. *Cerebral Cortex*, 12(4), 376–385.
32. <a name="cite_note-32" href="#cite_ref-32">^</a> Afif, A., Hoffmann, D., Minotti, L., Benabid, A. L., & Kahane, P. (2008). Middle short gyrus of the insula implicated in pain processing. *Pain*, 138(3), 546–555. [doi:10.1016/j.pain.2008.02.004](https://doi.org/10.1016/j.pain.2008.02.004)
33. <a name="cite_note-33" href="#cite_ref-33">^</a> Bijur, P. E., Latimer, C. T., & Gallagher, E. J. (2003). Validation of a verbally administered numerical rating scale of acute pain for use in the emergency department. *Academic Emergency Medicine*, 10(4), 390–392. [doi:10.1111/j.1553-2712.2003.tb01355.x](https://doi.org/10.1111/j.1553-2712.2003.tb01355.x)
34. <a name="cite_note-34" href="#cite_ref-34">^</a> Melzack, R., & Casey, K. L. (1968). Sensory, motivational, and central control determinants of pain: a new conceptual model. In D. R. Kenshalo (Ed.), *The Skin Senses* (pp. 423 ff.). Springfield, IL: Charles C. Thomas. *(Not consulted directly; page range not verified.)*
