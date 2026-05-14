# Psychophysical Scaling

**Psychophysical scaling** refers to the process of constructing quantitative representations of the relationship between physical stimulus magnitudes and their corresponding subjective experiences.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> Beginning with the foundational work of Weber and Fechner in the 19th century, psychophysical scaling has developed a range of methods for measuring perceived intensity, from classical ratio-scaling paradigms to modern approaches based on ordinal comparisons and Bayesian estimation.

## Classical approaches

### Weber's law and the JND

Ernst Heinrich Weber observed that the just noticeable difference (JND) between two stimuli is proportional to the magnitude of the stimuli. For a stimulus of intensity $I$, the smallest detectable change $\Delta I$ satisfies

$$\frac{\Delta I}{I} = k$$

where $k$ is a constant that depends on the sensory modality.<sup><a name="cite_ref-2" href="#cite_note-2">[2]</a></sup> Weber's law holds approximately across a wide range of intensities for many modalities, including loudness, brightness, and weight discrimination, though it breaks down near absolute threshold.

### Fechner's law

Gustav Fechner proposed that if each JND corresponds to an equal increment in subjective sensation, then integrating Weber's law yields a logarithmic relationship between stimulus intensity $I$ and perceived magnitude $S$:

$$S = k \ln\left(\frac{I}{I_0}\right)$$

where $I_0$ is the absolute threshold.<sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup> Fechner's derivation assumes that all JNDs are subjectively equal — an assumption that was later challenged by Stevens.

### Stevens' power law and magnitude estimation

S.S. Stevens proposed that the relationship between stimulus intensity and perceived magnitude follows a power law:

$$S = k I^n$$

where $n$ is an exponent characteristic of the sensory modality (e.g., approximately 0.6 for loudness of a 1000 Hz tone, 3.5 for electric shock, 0.33 for brightness).<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup>

Stevens introduced the method of **magnitude estimation**, in which observers assign numerical values to stimuli such that the ratios between numbers reflect the ratios between perceived magnitudes. Related methods include **magnitude production** (adjusting a stimulus to match a given number) and **ratio production** (adjusting a stimulus to be a specified ratio of a standard). Stevens also developed **cross-modality matching**, in which observers adjust a stimulus in one modality to match the perceived intensity of a stimulus in another modality (e.g., adjusting a handgrip force to match the loudness of a tone).<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup>

### Prothetic and metathetic continua

Stevens distinguished two classes of sensory continua.<sup><a name="cite_ref-5" href="#cite_note-5">[5]</a></sup> **Prothetic** continua concern "how much" — they are mediated by an additive physiological mechanism and include dimensions such as loudness, brightness, and pressure. **Metathetic** continua concern "what kind" or "where" — they involve a substitutive process and include dimensions such as pitch, visual position, and inclination. The two classes differ in several functional criteria: the subjective size of JNDs varies on prothetic continua but is approximately constant on metathetic continua; category rating scales are nonlinear on prothetic continua but roughly linear on metathetic ones.<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup>

## Critiques of direct scaling

### Response bias and context effects

Shepard argued that magnitude estimation conflates the subjective experience with an unknown response transformation function — the way observers map internal sensations to numerical responses may be nonlinear and idiosyncratic.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> Empirical support for this concern came from studies showing that power function exponents and psychophysical scale values vary with the range and distribution of stimuli presented, even when the physically identical stimuli are included in both conditions.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup>

Marks and colleagues demonstrated that cross-modality matches are context-dependent: changing the range of stimuli in one modality produces substantial shifts in the matching function, suggesting that observers are performing a relative judgment within the presented range rather than accessing an absolute subjective magnitude.<sup><a name="cite_ref-8" href="#cite_note-8">[8]</a></sup>

### Cross-modality matching and the common scale hypothesis

Stevens argued that the consistency of cross-modality matches across many pairs of modalities validates the existence of a single, modality-general subjective magnitude scale. However, Steingrimsson and Luce tested a key prediction of this hypothesis — cross-dimensional commutativity — and found that it was satisfied by only a minority of individual participants.<sup><a name="cite_ref-9" href="#cite_note-9">[9]</a></sup> This casts doubt on whether a common subjective magnitude scale genuinely exists across modalities, or whether cross-modality matches reflect a consistent response strategy rather than a common internal representation.

## Modern approaches

### Maximum Likelihood Difference Scaling (MLDS)

Developed by Maloney and Yang, MLDS asks observers to compare two *intervals* rather than assign numbers to individual stimuli.<sup><a name="cite_ref-10" href="#cite_note-10">[10]</a></sup> On each trial, the observer sees four stimuli $a, b, c, d$ ordered by physical intensity and judges whether the perceived difference between $a$ and $b$ is greater or less than the difference between $c$ and $d$. The perceptual scale is then reconstructed via maximum likelihood estimation under a model that assumes the perceived differences are corrupted by Gaussian noise. The resulting scale is an interval scale (unique up to affine transformation), not a ratio scale, but it avoids the response bias problems inherent in magnitude estimation because it only requires ordinal judgments about differences. MLDS has become widely used in vision science for estimating suprathreshold perceptual scales.<sup><a name="cite_ref-11" href="#cite_note-11">[11]</a></sup>

### Ordinal embedding and triplet comparisons

The method of triads presents observers with three stimuli $(a, b, c)$ and asks which of $b$ or $c$ is more similar to $a$. From many such judgments, the perceptual space is reconstructed using ordinal embedding algorithms such as t-distributed stochastic triplet embedding (t-STE) or soft ordinal embedding (SOE).<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> Unlike MLDS, triplet methods naturally generalise to multidimensional perceptual spaces, making them suitable for studying quality spaces such as colour, timbre, or texture. They share with MLDS the advantage of requiring only ordinal judgments, but they estimate a spatial embedding rather than a one-dimensional scale.

### Functional measurement and information integration theory

Norman Anderson's information integration theory takes a different approach to scaling: rather than measuring single-stimulus sensations, it studies how multiple stimulus dimensions combine.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> The key idea is that if the combination rule can be established (additive, multiplicative, or averaging), the perceptual scale is determined as a byproduct, without requiring magnitude estimation. Combination rules are tested by looking for parallelism (additivity) or fanning patterns (multiplication) in factorial plots of responses to stimuli that vary along two or more dimensions. This approach directly addresses the algebraic structure of stimulus combination.

### Thurstonian models and signal detection theory

In Thurstonian scaling, each stimulus is associated with a random variable on an internal continuum, and the observer's judgment is a noisy comparison of random variables.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup> Modern implementations use maximum likelihood or Bayesian estimation to fit the parameters of the internal distributions. The model naturally yields a probabilistic ordering: $P(a > b)$ for any stimulus pair, from which a latent interval scale can be recovered under suitable assumptions. This framework connects to the theory of semiorders ([Wikipedia](https://en.wikipedia.org/wiki/Semiorder)), which formalises the idea that discrimination has a threshold — two stimuli can only be reliably ordered if they differ by more than a just noticeable amount.<sup><a name="cite_ref-15" href="#cite_note-15">[15]</a></sup>

### Adaptive methods

Modern psychophysical experiments often use adaptive algorithms that choose which stimuli to present next based on previous responses, using Bayesian or information-theoretic criteria.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> These methods dramatically reduce the number of trials needed to estimate a perceptual scale. They are not a new theory of measurement but a practical advance that makes it feasible to scale large stimulus sets.

### The Luce–Narens–Steingrimsson axiomatic programme

Rather than assuming a particular functional form (power law, logarithmic law), the axiomatic programme developed by Luce, Narens, and Steingrimsson specifies testable behavioural axioms whose satisfaction or failure determines what scale type is warranted.<sup><a name="cite_ref-17" href="#cite_note-17">[17]</a></sup> For example, the axiom of *commutativity of successive ratio productions* — first tripling then doubling a subjective magnitude should yield the same result as first doubling then tripling — can be tested empirically. When the axiom holds, a ratio scale is justified; when it fails, only a weaker scale type is appropriate. This approach continues the tradition of Krantz, Luce, Suppes, and Tversky's *Foundations of Measurement*.<sup><a name="cite_ref-18" href="#cite_note-18">[18]</a></sup>

## Scale types and algebraic structure

The classification of scale types by their admissible transformations, introduced by Stevens and later formalised by the *Foundations of Measurement* tradition, associates each scale type with a group of transformations that preserve the empirically meaningful structure:<sup><a name="cite_ref-18_1" href="#cite_note-18">[18]</a></sup>

| Scale type | Admissible transformations | Meaningful statements | Example |
|---|---|---|---|
| Nominal | All permutations | Equality | Colour names |
| Ordinal | All monotone functions | Order | Hardness (Mohs) |
| Interval | Positive affine: $x \mapsto ax + b$ | Differences | Temperature (°C) |
| Ratio | Positive similarity: $x \mapsto ax$ | Ratios | Mass, length |

Algebraically, these correspond to increasingly constrained structures on the measured set: a set with equality, a totally ordered set, a torsor over an ordered group (where differences are meaningful but the zero is conventional), and a pointed ordered monoid or group (where both zero and ratios are meaningful).<sup><a name="cite_ref-18_2" href="#cite_note-18">[18]</a></sup>

## See also

- [Semiorder](https://en.wikipedia.org/wiki/Semiorder) (Wikipedia)
- [Stevens's power law](https://en.wikipedia.org/wiki/Stevens%27s_power_law) (Wikipedia)
- [Weber–Fechner law](https://en.wikipedia.org/wiki/Weber%E2%80%93Fechner_law) (Wikipedia)
- [Signal detection theory](https://en.wikipedia.org/wiki/Detection_theory) (Wikipedia)

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Marks, L.E. & Gescheider, G.A. (2002). Psychophysical Scaling. In H. Pashler & J. Wixted (Eds.), *Stevens' Handbook of Experimental Psychology* (3rd ed., Vol. 4). Wiley.
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2)* *[b](#cite_ref-2_1)*</sup> Gescheider, G.A. (1997). *Psychophysics: The Fundamentals* (3rd ed.). Erlbaum.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Stevens, S.S. (1957). On the Psychophysical Law. *Psychological Review*, 64, 153–181.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Stevens, S.S. (1959). Cross-Modality Validation of Subjective Scales for Loudness, Vibration, and Electric Shock. *Journal of Experimental Psychology*, 57, 201–209.
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5)* *[b](#cite_ref-5_1)*</sup> Stevens, S.S. & Galanter, E.H. (1957). Ratio Scales and Category Scales for a Dozen Perceptual Continua. *Journal of Experimental Psychology*, 54, 377–411.
6. <a name="cite_note-6" href="#cite_ref-6">^</a> Shepard, R.N. (1981). Psychological Relations and Psychophysical Scales: On the Status of "Direct" Psychological Measurement. *Journal of Mathematical Psychology*, 24, 21–57.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Ward, L.M. (1996). Intensity Resolution and Subjective Magnitude in Psychophysical Scaling. *Perception & Psychophysics*, 58(5), 793–801.
8. <a name="cite_note-8" href="#cite_ref-8">^</a> Marks, L.E., Szczesiul, R. & Ohlott, P. (1986). On the Cross-Modal Perception of Intensity. *Journal of Experimental Psychology: Human Perception and Performance*, 12(4), 517–534.
9. <a name="cite_note-9" href="#cite_ref-9">^</a> Steingrimsson, R. & Luce, R.D. (2010). Evaluating a Model of Global Psychophysical Judgments. *Psychological Review*, 117, 1247–1258.
10. <a name="cite_note-10" href="#cite_ref-10">^</a> Maloney, L.T. & Yang, J.N. (2003). Maximum Likelihood Difference Scaling. *Journal of Vision*, 3(8), 573–585.
11. <a name="cite_note-11" href="#cite_ref-11">^</a> Knoblauch, K. & Maloney, L.T. (2008). MLDS: Maximum Likelihood Difference Scaling in R. *Journal of Statistical Software*, 25(2), 1–26.
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Haghiri, S., Wichmann, F.A. & von Luxburg, U. (2020). Estimation of Perceptual Scales Using Ordinal Embedding. *Journal of Vision*, 20(9), 14.
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Anderson, N.H. (1996). *A Functional Theory of Cognition*. Erlbaum.
14. <a name="cite_note-14" href="#cite_ref-14">^</a> Thurstone, L.L. (1927). A Law of Comparative Judgment. *Psychological Review*, 34(4), 273–286.
15. <a name="cite_note-15" href="#cite_ref-15">^</a> Luce, R.D. (1956). Semiorders and a Theory of Utility Discrimination. *Econometrica*, 24(2), 178–191.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Bujia, G., Ahumada-Méndez, F., Méndez, A.J., Gómez-Sena, L. & Solovey, G. (2020). Adaptive Comparison Matrix: An Efficient Method for Psychological Scaling of Large Stimulus Sets. *PLOS ONE*, 15(6), e0233970.
17. <a name="cite_note-17" href="#cite_ref-17">^</a> Augustin, T. (2006). Stevens' Direct Scaling Methods and the Uniqueness Problem. *Psychometrika*, 71, 469–481.
18. <a name="cite_note-18">^</a> <sup>*[a](#cite_ref-18)* *[b](#cite_ref-18_1)* *[c](#cite_ref-18_2)*</sup> Krantz, D.H., Luce, R.D., Suppes, P. & Tversky, A. (1971). *Foundations of Measurement*, Vol. I. Academic Press. (Reprinted by Dover, 2007.)
