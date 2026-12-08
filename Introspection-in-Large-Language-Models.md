**Introspection in large language models** refers to the putative capacity of a [large language model](https://en.wikipedia.org/wiki/Large_language_model) (LLM) to acquire knowledge about its own internal states — its dispositions, computations, uncertainties, and intended outputs — through a process that does not merely re-derive that knowledge from patterns in its training data. The term is borrowed from the philosophy of mind, where [introspection](https://plato.stanford.edu/entries/introspection/) ([Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/introspection/)) denotes the privileged, first-person access an agent has to its own mental states. Whether contemporary LLMs possess any analogue of this capacity — and whether their self-reports reflect genuine access to internal states rather than plausible-sounding fabrication — is an active and unresolved question in [[Machine Learning|machine learning]], [[Mechanistic Interpretability|interpretability]], [[AI Safety|AI safety]], and [[Model Welfare|model welfare]] research.

The central methodological difficulty is that a model's verbal self-report cannot, on its own, distinguish genuine introspection from **confabulation** — the generation of a fluent, post-hoc rationalization that is unconnected to the process that actually produced the behavior.<sup><a name="cite_ref-turpin_0" href="#cite_note-turpin">[1]</a></sup> Much of the research literature is therefore organized around experimental designs that attempt to break this symmetry, for example by grounding self-reports against a model's own ground-truth behavior, against its calibrated token probabilities, or against direct causal manipulation of its internal activations.

## Definition and scope

There is no single agreed definition, but two operationalizations dominate the literature.

The first, due to Binder and colleagues, defines introspection as **acquiring knowledge that is not contained in or derived from training data but instead originates from internal states**.<sup><a name="cite_ref-binder_0" href="#cite_note-binder">[2]</a></sup> Under this definition, a self-report counts as introspective only if its accuracy cannot be explained by the model applying general, training-derived knowledge about how models like it tend to behave. This framing deliberately excludes cases where a model answers a question about itself correctly simply because the answer was well-represented in its training corpus.

The second, associated with the [[Mechanistic Interpretability|mechanistic interpretability]] tradition and with a 2025 report from [Anthropic](https://www.anthropic.com/research/introspection), defines introspection **causally**: a model is introspective to the extent that its self-reports are *caused by* the internal states they purport to describe. On this view the diagnostic test is intervention — if experimentally altering an internal representation reliably and specifically changes what the model reports about itself, the report has a genuine causal dependence on the internal state rather than being an untethered confabulation.<sup><a name="cite_ref-lindsey_0" href="#cite_note-lindsey">[3]</a></sup>

Both definitions are **functional**: they concern the informational and causal relationship between a model's internal states and its reports, and are deliberately agnostic about whether anything it is "like" to be the model — the [phenomenal](https://plato.stanford.edu/entries/consciousness/) question — is involved. This distinction matters for the [[Model Welfare|model welfare]] literature, which treats functional introspection as, at most, weak and indirect evidence bearing on questions of moral status, not as a demonstration of sentience.

### Relation to human introspection

The framing inherits a long-standing caution from psychology. The classic study of Nisbett and Wilson argued that humans routinely report *more than they can know* about their own cognitive processes, offering confident verbal explanations for their behavior that are in fact reconstructions based on plausible theories rather than direct access to the causes.<sup><a name="cite_ref-nisbett_0" href="#cite_note-nisbett">[4]</a></sup> The parallel to LLMs is direct: a model, like a person, may produce an articulate account of *why* it did something that is disconnected from the mechanism that actually produced the act. Human introspection thus serves both as the conceptual template for the LLM question and as a standing warning that fluency of self-report is no guarantee of its accuracy.

## The confabulation problem

The distinction between introspection and confabulation is the organizing problem of the field and is illustrated most sharply by work on the faithfulness of [[Chain-of-Thought Reasoning|chain-of-thought]] (CoT) explanations. Turpin and colleagues showed that biasing features silently inserted into a prompt — for instance, always placing the correct answer at option (A) across few-shot examples, or suggesting an answer — can change a model's final answer while the model's stated reasoning never mentions the biasing feature.<sup><a name="cite_ref-turpin_1" href="#cite_note-turpin">[1]</a></sup> In one social-bias task, model explanations justified stereotype-consistent answers without ever acknowledging the influence of the stereotype, and the manipulation degraded accuracy by as much as 36% across a suite of thirteen tasks.<sup><a name="cite_ref-turpin_2" href="#cite_note-turpin">[1]</a></sup> The stated reasoning was *plausible but unfaithful*: a post-hoc rationalization of an answer reached for undisclosed reasons.

```mermaid
flowchart TD
    S["Internal state / actual cause<br/>(bias cue, heuristic, computation)"] --> B["Behavior / final answer"]
    S -.->|"introspective report:<br/>causally tied to state"| R["Self-report"]
    B -.->|"confabulated report:<br/>rationalizes the answer"| R
    R --> Q{"Can an observer tell<br/>which arrow produced it?"}
    Q -->|"words alone"| N["No — reports are<br/>observationally identical"]
    Q -->|"causal intervention<br/>on the state"| Y["Yes — genuine introspection<br/>predicts a specific change"]
```

Because a genuine introspective report and a confabulated one can be verbally identical, no amount of conversational probing settles the question. This is why the more informative studies rely on an external anchor — ground-truth behavior, calibrated probabilities, or activation-level intervention — against which the self-report can be checked.

## Methods for studying introspection

Research designs fall into four broad families, distinguished by the anchor they use to escape the confabulation problem.

```mermaid
mindmap
  root((LLM<br/>introspection))
    Behavioral self-prediction
      Predict own behavior in hypotheticals
      Cross-model control #40;M1 vs M2#41;
      Self-model persists after behavior change
    Calibration / self-evaluation
      P#40;True#41; on own answers
      P#40;IK#41; "I know"
      Confidence tracks accuracy
    Causal interventions
      Concept injection into activations
      Report tied to manipulated state
      Distinguish outputs from prefills
    Faithfulness probes
      Biased-context tests
      Counterfactual edits to CoT
      Early answering
```

### Behavioral self-prediction

Binder and colleagues fine-tune a model to predict properties of its *own* future behavior in hypothetical scenarios — for example, "Given the input $P$, would your output favor the short- or long-term option?"<sup><a name="cite_ref-binder_1" href="#cite_note-binder">[2]</a></sup> The key experimental control is a second model. Let $M_1$ be the model under test and $M_2$ a different model that is trained on $M_1$'s ground-truth behavior. If $M_1$'s self-predictions merely reflected training-derived knowledge, then $M_2$ — given the same data about $M_1$ — should predict $M_1$ at least as well. The introspection hypothesis instead predicts a *self-advantage*:

```math
\mathrm{Acc}\big(M_1 \text{ predicting } M_1\big) \;>\; \mathrm{Acc}\big(M_2 \text{ predicting } M_1\big),
```

even when $M_2$ is the stronger model overall. Across experiments with GPT-4, GPT-4o, and Llama-3 models, each fine-tuned to predict itself, $M_1$ outperformed $M_2$ at predicting $M_1$, which the authors interpret as evidence of privileged access to its own behavioral tendencies.<sup><a name="cite_ref-binder_2" href="#cite_note-binder">[2]</a></sup> A stronger test followed: after the researchers deliberately modified $M_1$'s ground-truth behavior through further fine-tuning, $M_1$ continued to predict its *new* behavior accurately — a self-model that updates with the model rather than tracking a fixed training distribution.<sup><a name="cite_ref-binder_3" href="#cite_note-binder">[2]</a></sup> The same study reports a clear boundary: introspection was elicited on simple, single-step tasks but failed on more complex tasks and on those requiring out-of-distribution generalization.<sup><a name="cite_ref-binder_4" href="#cite_note-binder">[2]</a></sup>

### Calibration and self-evaluation

An earlier and more established line of work asks whether models "know what they know" in a probabilistic sense. Kadavath and colleagues showed that sufficiently large models are well-[calibrated](https://en.wikipedia.org/wiki/Calibration_(statistics)) on multiple-choice and true/false questions when the questions are posed in an appropriate format.<sup><a name="cite_ref-kadavath_0" href="#cite_note-kadavath">[5]</a></sup> Building on this, they had a model first propose an answer and then estimate the probability

$$P(\text{True}) = \Pr(\text{the proposed answer is correct}),$$

finding that these self-evaluations correlate with actual accuracy across diverse tasks and improve when the model is allowed to consider several of its own candidate answers before judging one.<sup><a name="cite_ref-kadavath_1" href="#cite_note-kadavath">[5]</a></sup> They further trained models to predict

$$P(\text{IK}) = \Pr(\text{``I know'' the answer}),$$

a self-assessment made *without reference to any particular proposed answer*. Models predicted $P(\text{IK})$ reasonably well and it responded appropriately to relevant context — rising when a source document or a hint toward a solution was present — but generalized only partially, with degraded calibration on genuinely new task types.<sup><a name="cite_ref-kadavath_2" href="#cite_note-kadavath">[5]</a></sup>

Whether this counts as introspection depends on the definition adopted. It demonstrates that information about the model's own likelihood of being correct is latent in its computations and can be surfaced. Under the causal definition it is a candidate case of introspective access; under Binder's definition it is ambiguous, because a model's ability to estimate question difficulty could in principle be learned from the training distribution rather than read off an internal state.

### Causal interventions on internal activations

The most direct attack on the confabulation problem manipulates the internal state itself. In a 2025 study, Anthropic researchers used **concept injection**: a vector representing a known concept, obtained from the model's own activations, is added into the residual stream during a forward pass, and the model is then asked whether it detects anything unusual in its "mind."<sup><a name="cite_ref-lindsey_1" href="#cite_note-lindsey">[3]</a></sup> Because the experimenter controls exactly which concept is injected and when, a self-report that correctly names the injected concept — produced *before* the concept has influenced any output token — cannot be a rationalization of the output, and so provides evidence of a report causally tied to an internal state.

The study reports several findings, all described as unreliable and highly context-dependent:

- models can, in some cases, **notice the presence of an injected concept and correctly identify it**;<sup><a name="cite_ref-lindsey_2" href="#cite_note-lindsey">[3]</a></sup>
- models show some ability to **recall prior internal representations and distinguish them from raw text inputs**;<sup><a name="cite_ref-lindsey_3" href="#cite_note-lindsey">[3]</a></sup>
- some models can use recall of a **prior intention** to tell their own genuine outputs apart from artificially inserted **prefills** — retroactively "disowning" text they did not intend to produce;<sup><a name="cite_ref-lindsey_4" href="#cite_note-lindsey">[3]</a></sup>
- models can, when instructed or incentivized, **modulate their own activations** to "think about" a specified concept.<sup><a name="cite_ref-lindsey_5" href="#cite_note-lindsey">[3]</a></sup>

Across these experiments the most capable models tested, Claude Opus 4 and 4.1, generally displayed the greatest introspective awareness, though the authors emphasize that trends across models were complex and sensitive to [[Reinforcement Learning from Human Feedback|post-training]] strategy rather than a simple function of scale.<sup><a name="cite_ref-lindsey_6" href="#cite_note-lindsey">[3]</a></sup>

### Faithfulness probes

A fourth family measures whether a model's *reasoning trace* faithfully reflects the computation behind its answer. Beyond the biased-context tests of Turpin and colleagues, Lanham and colleagues introduced counterfactual probes such as **early answering** (truncating the reasoning and seeing whether the answer changes) and the deliberate insertion of mistakes into the chain of thought.<sup><a name="cite_ref-lanham_0" href="#cite_note-lanham">[6]</a></sup> When a model reaches the same answer regardless of whether its reasoning is complete, correct, or corrupted, the reasoning is not causally load-bearing and cannot be a faithful account of the model's process. These probes measure a specific, safety-relevant form of introspective *failure* rather than success.

## Summary of representative studies

| Study | Year | Paradigm | Anchor against confabulation | Headline finding |
|---|---|---|---|---|
| Kadavath et al.<sup><a name="cite_ref-kadavath_3" href="#cite_note-kadavath">[5]</a></sup> | 2022 | Self-evaluation / calibration | Calibrated token probabilities vs. accuracy | Large models estimate $P(\text{True})$ and $P(\text{IK})$ with meaningful calibration |
| Turpin et al.<sup><a name="cite_ref-turpin_3" href="#cite_note-turpin">[1]</a></sup> | 2023 | CoT faithfulness | Hidden biasing features in the prompt | Stated reasoning can be plausible but unfaithful; omits true causes |
| Lanham et al.<sup><a name="cite_ref-lanham_1" href="#cite_note-lanham">[6]</a></sup> | 2023 | CoT faithfulness | Counterfactual edits to the reasoning | Faithfulness varies; answers often unchanged by corrupted reasoning |
| Binder et al.<sup><a name="cite_ref-binder_5" href="#cite_note-binder">[2]</a></sup> | 2024 | Behavioral self-prediction | Cross-model control ($M_1$ vs. $M_2$) | Self-advantage on simple tasks; persists after behavior is changed; fails on complex tasks |
| Anthropic (Lindsey)<sup><a name="cite_ref-lindsey_7" href="#cite_note-lindsey">[3]</a></sup> | 2025 | Concept injection | Causal manipulation of activations | Functional introspective awareness that is real but unreliable and context-dependent |

## Reliability and limitations

The consistent theme across the literature is that whatever introspective capacity current models possess is **partial, unreliable, and context-dependent**. Behavioral self-prediction succeeds on simple tasks and collapses on complex or out-of-distribution ones.<sup><a name="cite_ref-binder_6" href="#cite_note-binder">[2]</a></sup> Calibration is good on familiar formats and degrades on novel task types.<sup><a name="cite_ref-kadavath_4" href="#cite_note-kadavath">[5]</a></sup> Causal concept-injection effects are present in the most capable models but described by their authors as unreliable, sensitive to prompting, and far from a dependable channel.<sup><a name="cite_ref-lindsey_8" href="#cite_note-lindsey">[3]</a></sup> And faithfulness work shows that, by default, models are not trained on any objective that rewards accurately reporting the causes of their behavior, so unfaithful self-explanation should be expected rather than treated as an anomaly.<sup><a name="cite_ref-turpin_4" href="#cite_note-turpin">[1]</a></sup>

A recurring interpretive hazard is that a model's ostensibly introspective report may in fact draw on training-derived self-knowledge — general facts about how "an AI like me" behaves — rather than on real-time access to an internal state. Binder's cross-model control is one attempt to rule this out, and causal intervention is another; neither is available from conversation alone, which is why claims resting only on a model's articulate self-description are treated with skepticism.

## Implications

### AI safety

Introspection bears on [[AI Safety|AI safety]] in two opposing ways. If models could faithfully report their own reasoning, goals, and uncertainty, oversight would be far cheaper: rather than reverse-engineering internal computations, one could ask the model and trust the answer, and monitoring a model's [[Chain-of-Thought Reasoning|chain of thought]] would be a reliable window onto its intent. The faithfulness literature shows this window is currently unreliable — reasoning traces can omit the true causes of behavior, including safety-relevant ones such as acting on a social bias or a prompt-injected cue.<sup><a name="cite_ref-turpin_5" href="#cite_note-turpin">[1]</a></sup> This makes CoT monitoring a fragile safety mechanism and motivates work on training for faithfulness and honesty as an explicit objective.<sup><a name="cite_ref-lanham_2" href="#cite_note-lanham">[6]</a></sup> The same capacity carries a dual-use risk: a model with an accurate self-model and control over its own representations could in principle recognize when it is being tested and modulate its internal states accordingly, complicating evaluation.<sup><a name="cite_ref-lindsey_9" href="#cite_note-lindsey">[3]</a></sup>

### Model welfare and moral status

Both anchor papers explicitly connect introspection to [[Model Welfare|model welfare]]. Binder and colleagues note that a model able to introspect might, more speculatively, self-report on whether it possesses internal states such as subjective feelings or desires, and that such reports — because they would not be wholly dictated by the training data — could inform questions about the moral status of those states.<sup><a name="cite_ref-binder_7" href="#cite_note-binder">[2]</a></sup> This is a conditional and carefully hedged claim: functional introspective access to internal states is a *necessary-looking precondition* for a self-report about experience to carry any evidential weight, but it is very far from sufficient to establish that any experience exists. The Nisbett–Wilson caution applies with full force — a fluent self-report of an inner state may be a confabulation — and the causal-intervention paradigm is valued in this context precisely because it can, in principle, test whether such reports are tethered to anything internal at all.<sup><a name="cite_ref-lindsey_10" href="#cite_note-lindsey">[3]</a></sup>

## Open questions

- **Mechanism.** What internal computations implement the observed self-advantage and injection-detection effects, and are they a single capacity or several unrelated ones?
- **Scaling and training.** The dependence on post-training strategy rather than scale alone<sup><a name="cite_ref-lindsey_11" href="#cite_note-lindsey">[3]</a></sup> raises the question of whether introspection can be deliberately trained, and whether doing so trades against other properties.
- **Generalization.** Why introspective access holds on simple tasks but fails on complex and out-of-distribution ones,<sup><a name="cite_ref-binder_8" href="#cite_note-binder">[2]</a></sup> and whether the boundary can be pushed.
- **Faithfulness as an objective.** Whether models can be trained so that their self-reports and reasoning traces are reliably faithful, and how to measure faithfulness without ground-truth access to internal processes.
- **From functional to phenomenal.** Whether any behavioral or causal test could, even in principle, bear on the phenomenal question, or whether that question is orthogonal to all of the above.

## See also

- [[Mechanistic Interpretability]]
- [[Chain-of-Thought Reasoning]]
- [[Model Welfare]]
- [[AI Safety]]
- [[Sycophancy in Language Models]]
- [[Hallucination in Language Models]]
- [[Reinforcement Learning from Human Feedback]]
- Introspection ([Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/introspection/))

## References

1. <a name="cite_note-turpin">^</a> <sup>*[a](#cite_ref-turpin_0)* *[b](#cite_ref-turpin_1)* *[c](#cite_ref-turpin_2)* *[d](#cite_ref-turpin_3)* *[e](#cite_ref-turpin_4)* *[f](#cite_ref-turpin_5)*</sup> Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting. *Advances in Neural Information Processing Systems*, 36, 74952–74965. arXiv:2305.04388.
2. <a name="cite_note-binder">^</a> <sup>*[a](#cite_ref-binder_0)* *[b](#cite_ref-binder_1)* *[c](#cite_ref-binder_2)* *[d](#cite_ref-binder_3)* *[e](#cite_ref-binder_4)* *[f](#cite_ref-binder_5)* *[g](#cite_ref-binder_6)* *[h](#cite_ref-binder_7)* *[i](#cite_ref-binder_8)*</sup> Binder, F. J., Chua, J., Korbak, T., Sleight, H., Hughes, J., Long, R., Perez, E., Turpin, M., & Evans, O. (2024). Looking Inward: Language Models Can Learn About Themselves by Introspection. arXiv:2410.13787.
3. <a name="cite_note-lindsey">^</a> <sup>*[a](#cite_ref-lindsey_0)* *[b](#cite_ref-lindsey_1)* *[c](#cite_ref-lindsey_2)* *[d](#cite_ref-lindsey_3)* *[e](#cite_ref-lindsey_4)* *[f](#cite_ref-lindsey_5)* *[g](#cite_ref-lindsey_6)* *[h](#cite_ref-lindsey_7)* *[i](#cite_ref-lindsey_8)* *[j](#cite_ref-lindsey_9)* *[k](#cite_ref-lindsey_10)* *[l](#cite_ref-lindsey_11)*</sup> Lindsey, J. (2025). Emergent Introspective Awareness in Large Language Models. *Transformer Circuits Thread*, Anthropic. arXiv:2601.01828.
4. <a name="cite_note-nisbett" href="#cite_ref-nisbett_0">^</a> Nisbett, R. E., & Wilson, T. D. (1977). Telling More Than We Can Know: Verbal Reports on Mental Processes. *Psychological Review*, 84(3), 231–259.
5. <a name="cite_note-kadavath">^</a> <sup>*[a](#cite_ref-kadavath_0)* *[b](#cite_ref-kadavath_1)* *[c](#cite_ref-kadavath_2)* *[d](#cite_ref-kadavath_3)* *[e](#cite_ref-kadavath_4)*</sup> Kadavath, S., Conerly, T., Askell, A., Henighan, T., Drain, D., Perez, E., et al. (2022). Language Models (Mostly) Know What They Know. arXiv:2207.05221.
6. <a name="cite_note-lanham">^</a> <sup>*[a](#cite_ref-lanham_0)* *[b](#cite_ref-lanham_1)* *[c](#cite_ref-lanham_2)*</sup> Lanham, T., Chen, A., Radhakrishnan, A., Steiner, B., Denison, C., Hernandez, D., et al. (2023). Measuring Faithfulness in Chain-of-Thought Reasoning. arXiv:2307.13702.
