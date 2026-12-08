Almost every experiment in this literature has the same outward shape. A person sits in front of a screen, is told to make a number go up, and is watched while trying. The number may be called points, dollars, apples or treasure; the screen may show cards, slot machines, balloons, planets or a spaceship. What the experimenter records is rarely the number itself.

Four things vary from one such experiment to the next, and between them they account for most of the design space:

1. **What the number is made of.** Bare feedback ("Correct!"), points, money, juice, or the absence of pain.
2. **What has to be learned to raise it.** An arbitrary mapping discoverable only through feedback, or a structure stated outright in the instructions, where the difficulty lies in planning, execution or self-control.
3. **What is actually measured.** Sometimes the score. More often a derived quantity — a switch probability, an exit threshold, a response bias, a regression coefficient — that the participant is not trying to optimise and frequently cannot report.
4. **What the environment does behind the participant's back.** Fixed transition probabilities, drifting payoffs, asymmetric reinforcement schedules, or another human player.

Properties 1 and 2 are independent. Primate electrophysiology typically pairs an arbitrary cue with a primary outcome; Space Fortress pairs a thoroughly non-arbitrary sensorimotor skill with a score that exists only inside the game.

This article describes the principal paradigms one at a time. Each entry gives the question the experiment was built to answer; the instructions a participant receives; a single trial from that participant's point of view; the environment those trials are drawn from; the results; and where the experiment has been repeated, adapted, or run on a language model.

## Scope and conventions

The article covers tasks with an explicit, participant-visible objective to maximise. It excludes purely observational paradigms and tasks scored only by accuracy, except where needed for contrast. Behavioural-economic games are included where the object of study is how people compute the quantity they are maximising — whether fairness, reciprocity or emotion enter the objective function alongside money.

Claims are attributed to the papers that make them. References whose bibliographic details could not be verified against a primary source in preparation are marked with a dagger (†); page ranges and author lists in those entries should be checked before reuse.

| Family | Task | Score content | Measured quantity |
|---|---|---|---|
| Complex skill | Space Fortress | Game points only | Learning curve under different training schedules |
| Category learning | Weather Prediction | Correct / incorrect | Learning curve; strategy class |
| Valenced learning | Probabilistic Selection | Correct / incorrect | Choose-A vs avoid-B asymmetry |
| Habit | Slips-of-action | Points | Commission errors on devalued outcomes |
| Planning | Two-step task | Money | Reward × transition interaction |
| Exploration | Restless bandit, Horizon task | Points → money | Exploratory choice rate; directed vs random |
| Foraging | Patch-leaving | Apples → money | Deviation from optimal exit threshold |
| Incentive motivation | Monetary Incentive Delay | Money | Anticipation vs outcome signals |
| Effort | EEfRT | Money | Proportion of hard-task choices |
| Reward sensitivity | Probabilistic Reward Task | 5-cent feedback | Response bias |
| Risk | Iowa Gambling, BART | Play money; points | Deck preference; pump count |
| Affect | Happiness probe task | Money | Rating as function of expectation and error |
| Primary reward | Juice instrumental, pain avoidance | Juice; thermal pain | Prediction-error correlates |
| Objective function | Ultimatum, Trust, Justice Game | Money | Deviation from payoff maximisation |
| Symbolic reward | Token reinforcement | Poker chips | Whether behaviour is sustained |

---

## Space Fortress

**Question.** Not a hypothesis about the score. The task was the instrument of the Learning Strategies Project, whose stated aims were to examine whether there are learning strategies that in some circumstances make practice more efficient, and whether such strategies can be implemented in microprocessor-based simulation games.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup> The independent variable is the structure of practice; the score and later transfer performance are the dependent variables.

**Instructions.** Destroy the fortress at the centre of the screen and protect your ship. The fortress must first be hit ten times, with at least 250 ms between missiles, after which it becomes vulnerable and can be killed by two shots fired less than 250 ms apart. Mines will appear; a letter shown when a mine arrives tells you whether it is friend or foe, checked against a memory set given before the block. Foe mines require switching weapon systems by pressing a button twice with a 250–400 ms gap between presses; friend mines should simply be shot, which energises them so they fly into the fortress. Your ship flies in a frictionless environment. You begin with 100 missiles.<sup><a name="cite_ref-2_0" href="#cite_note-2">[2]</a></sup>

**One trial.** There are no discrete trials; play is continuous within a block. A representative moment: the ship is drifting upper-left with the fortress vulnerability index reading 6, and a letter flashes at screen centre identifying an incoming mine as a foe. The participant double-presses the weapon-switch button within the 250–400 ms window, rotates the ship with a lateral stick movement, and fires. The mine is destroyed: +30 points, and the four-second window before the next mine opens, during which missiles fired at the fortress will again count. Had the participant instead ignored the mine, it would have reached the ship: −50 points for damage, and a fourth such event would destroy the ship for a further −100 and reset the game.

**Environment.** Point values are fixed: fortress hit +4, fortress destroyed +100, bonus +100, foe mine killed +30, friend mine energised +20; ship damaged −50, destroyed −100, and −3 for each shot fired with an empty magazine. Mines appear with a 10-second response window and a 4-second inter-mine gap, and while a mine is present the participant's missiles have no effect on the fortress. A symbol stream beneath the fortress includes a dollar sign that always appears twice in succession; pressing one of two buttons during its second appearance yields either 100 points or 50 additional missiles. The whole game is defined by fifty parameters that can be modified between or during blocks, and 150 variables are logged per block. Participants were screened on an aiming drill correlating $r = 0.44$ with eventual game success, with a threshold of 31 mines destroyed in two minutes, and stratified into five expertise levels.

The authors state three development goals — a task representative of real-life tasks, dimensions of difficulty of theoretical interest, and sustained interest across extended practice — and name the hazard they designed against: that one property comes to dominate so that the task effectively simplifies, or that a loophole permits the goal to be reached without acquiring the complex skill. They report that earlier versions suffered from this and that in the released version optimal scoring requires attending to all game elements.

**Results.** Variable-priority training, in which participants are instructed to emphasise different game components at different times, accelerated learning and maximised task mastery relative to fixed-emphasis practice.<sup><a name="cite_ref-3" href="#cite_note-3">[3]</a></sup>

**Replications and variants.** A subsequent study found that performance gains from directed training did not transfer to untrained tasks.<sup><a name="cite_ref-4" href="#cite_note-4">[4]</a></sup> The game has been reimplemented repeatedly for cognitive-training and expertise research.† No language-model version exists, the task being real-time and sensorimotor.

---

## Weather Prediction Task

**Question.** Whether probabilistic classification can be acquired by a non-declarative system independent of the medial temporal lobe, tested by comparing amnesic patients with controls.<sup><a name="cite_ref-5_0" href="#cite_note-5">[5]</a></sup>

**Instructions.** On each trial you will see one, two or three cards. Predict whether the weather will be sunny or rainy. You will be told immediately whether you were right.

**One trial.** The screen shows two tarot-style cards, one bearing diamonds and one bearing circles. The participant presses the key for "rain". The screen reports that the outcome was sunshine — the trial is scored incorrect — and the next card combination appears. Nothing about the individual cards is revealed; the participant must infer their predictive weight across many trials.

**Environment.** The 1994 study used three separate tasks, each with four cues probabilistically associated with one of two outcomes; the weather cover story is the instantiation that became standard.<sup><a name="cite_ref-5_1" href="#cite_note-5">[5]</a></sup> In that version four cards bearing distinct geometric patterns (squares, diamonds, circles, triangles) combine into fourteen usable patterns of one to three cards.<sup><a name="cite_ref-6" href="#cite_note-6">[6]</a></sup> Each pattern carries a fixed probability of sunshine, and because no cue is deterministic the maximum attainable accuracy in the original version is around 67%.<sup><a name="cite_ref-6b" href="#cite_note-6">[6]</a></sup> Sessions typically run 50–200 trials. The probabilistic structure is the design's central device: it prevents one-shot rule discovery and forces incremental learning, which is what makes the task a putative probe of striatal rather than declarative memory.

**Results.** In each of the three tasks amnesic patients learned gradually at the same rate as controls, improving from 50% to roughly 65% correct, while remaining impaired on declarative memory for the training episode. The authors also report a limit on the dissociation: beyond about 50 trials declarative memory does contribute, and controls eventually outperformed the patients. A second experiment showed significant savings across a five-minute interruption in both groups, ruling out short-term maintenance of the cue–outcome associations.

**Replications and variants.** A strategy analysis found that participants solve the task in at least three qualitatively different ways — an optimal multi-cue strategy, a one-cue strategy that ignores the remaining cards, and a "singleton" strategy that learns only the four single-card patterns — so that group averages may aggregate over people performing different computations.<sup><a name="cite_ref-7" href="#cite_note-7">[7]</a></sup> Paired-associate variants substitute an observational learning phase for trial-and-error feedback.†

---

## Probabilistic Selection Task

**Question.** A prediction of a computational model of basal-ganglia function in which dopamine bursts drive learning in a D1-mediated "Go" pathway and dopamine dips drive learning in a D2-mediated "NoGo" pathway.<sup><a name="cite_ref-8_0" href="#cite_note-8">[8]</a></sup> The model predicts that dopamine-depleted Parkinson's patients off medication are impaired at learning from positive feedback but enhanced at learning from negative feedback, and that medication reverses the pattern — in part because D2 agonists tonically occupy receptors and so fill in the phasic dips.

**Instructions.** Two symbols will appear. Choose one. You will be told whether your choice was correct. The feedback is probabilistic, so a correct choice will sometimes be called incorrect; try to pick the symbol that is more often right.

**One trial.** Two hiragana characters appear side by side, the pair internally labelled AB. The participant presses a key on the left of the keyboard, selecting the left-hand character, which happens to be A. The screen displays "Correct!" — as it does on 80% of AB trials when A is chosen. The next pair appears in randomised screen positions. Later, in the test phase, a novel pair AE appears; the participant chooses, and this time no feedback follows at all.

**Environment.** Three training pairs with fixed reinforcement rates: A is correct on 80% of AB trials, C on 70% of CD trials, E on 60% of EF trials. Hiragana-to-label assignment is randomised across participants and characters are chosen to minimise verbal encoding; screen positions are randomised across trials. Training continues to a performance criterion. The test phase presents novel recombinations — AC, AD, AE, AF against BC, BD, BE, BF — without feedback.

The recombination is the load-bearing design element, and the authors state the reason: learning to choose A over B could be accomplished either by learning that A leads to positive feedback or that B leads to negative feedback, or both. Testing A and B against intermediate-value stimuli separates the two. The authors justify calling the task procedural on the grounds that participants may know which stimulus they chose but are unlikely to be aware of the detailed influence of feedback history.

**Results.** Thirty patients and nineteen age-matched seniors; off-medication sessions followed a mean 18 h abstinence. The medication × test-condition interaction was significant, $F(1,26) = 4.3$, $p < .05$: patients on medication tended to choose A, patients off medication tended to avoid B, and controls showed no asymmetry. A trial-to-trial analysis found that off-medication patients switched choices after negative feedback more often than medicated patients, $F(1,26) = 5.62$, with no group difference in the efficacy of positive feedback. The authors report a result their model does not predict: patients outperformed healthy seniors overall, for which they offer differential exclusion criteria or a Hawthorne effect as candidates.

**Replications and variants.** The paradigm has been extended to genetic dissociations of dopaminergic contributions to exploration and exploitation† and is widely used in computational psychiatry. A closely related instrumental-learning task with four interleaved two-armed bandits, each identified by a symbol pair, is used to estimate separate learning rates for positive and negative prediction errors — the "optimism bias".<sup><a name="cite_ref-9_0" href="#cite_note-9">[9]</a></sup> That variant has been administered to language models as a text prompt in which past outcomes are listed and the model names its next machine; most models tested showed a very strong optimism bias.<sup><a name="cite_ref-10_0" href="#cite_note-10">[10]</a></sup>

---

## Slips-of-action and outcome devaluation

**Question.** Whether human instrumental behaviour, like that of overtrained rodents, becomes insensitive to the current value of its outcome — the canonical test separating goal-directed from habitual control.<sup><a name="cite_ref-11_0" href="#cite_note-11">[11]</a></sup>

**Instructions.** In training: a closed box will appear with a fruit pictured on the front. Press the correct key to open it and collect the fruit inside, which is worth points. In the test: some fruits have been crossed out. Responding for a crossed-out fruit will now subtract points, so press only when the box contains a fruit that is still valuable.

**One trial.** Training: a box showing bananas appears; the participant presses the right-hand key; the box opens to reveal a coconut and points are added. Test: a devaluation screen displays all six outcome fruits for several seconds with two — say coconut and pear — crossed in red. A rapid stream of stimulus boxes follows. The bananas box appears again. The correct response is now to withhold, because bananas signal the coconut. Pressing anyway is a slip of action. No feedback is given, so nothing new can be learned during the test.

**Environment.** Six stimulus–response–outcome triplets are trained, with the fruit pictures serving as both stimuli and outcomes. Congruent triplets pair a stimulus with an outcome of the same identity; incongruent triplets cross them, so that the correct response can only be derived by retrieving the outcome. A documented port of the simplified version uses twelve fruits, six appearing as stimuli on the outside of boxes and six as outcomes inside, uniquely paired.<sup><a name="cite_ref-58_0" href="#cite_note-58">[58]</a></sup> Test blocks each begin with a fresh devaluation screen shown for about 5 s, followed by trials with roughly a 1 s response window and a 1 s inter-trial interval — fast enough to stress outcome retrieval. Block structure varies by study: nine blocks of twelve trials (108 total, each outcome devalued three times, giving 36 devalued and 72 valued trials) in one published variant, six blocks of twenty-four in another. A baseline block with the same timing, but in which the crossed-out items are the *stimuli* rather than the outcomes, controls for general response inhibition.<sup><a name="cite_ref-12" href="#cite_note-12">[12]</a></sup> The conventional summary measure is a devaluation sensitivity index: the proportion of responses to still-valuable outcomes minus the proportion to devalued ones.<sup><a name="cite_ref-58_1" href="#cite_note-58">[58]</a></sup>

**Results.** Commission errors on devalued trials are interpreted as habitual stimulus–response control. Parkinson's patients show both impaired acquisition and more slips of action, with poor performance predicted by symptom severity.

**Replications and variants.** Five attempts to demonstrate that overtraining increases habitual control in humans failed across variants of four published devaluation paradigms.<sup><a name="cite_ref-13" href="#cite_note-13">[13]</a></sup> A structural criticism bears on the score itself: because all outcomes are worth points during training, the specific fruit identity is irrelevant to earning, so participants may never encode outcomes as goals. A symmetrical outcome-revaluation task, in which half the outcomes are worthless from the start, was designed to repair this.<sup><a name="cite_ref-14" href="#cite_note-14">[14]</a></sup>

---

## The two-step task

**Question.** Whether the ventral striatal prediction-error signal is a *pure* model-free report, as standard dopamine accounts assume. Establishing that behaviour mixes model-free and model-based control is the enabling step; the test is then whether the neural signal dissociates from behaviour as a pure model-free signal should.<sup><a name="cite_ref-15_0" href="#cite_note-15">[15]</a></sup>

**Instructions.** Choose one of two symbols. Your choice will usually, but not always, take you to a particular second screen, and that relationship will not change. On the second screen, choose again; that choice may or may not pay out money. How likely each second-stage option is to pay will drift over the course of the experiment, so keep learning. Each first-stage option is primarily associated with one of the second-stage states, though you are not told which.

**One trial.** Two Tibetan characters appear in coloured boxes. The participant presses a button to choose the left one within the 2 s deadline; the chosen box rises to the top of the screen and the other fades. The pink second-stage state appears — the *rare* transition, since this first-stage choice usually leads to the green state. The participant chooses one of the two pink options, and the image of a pound coin appears: reward. The next trial begins after a short interval. The diagnostic question is what the participant does *next*: a reinforcement learner repeats the first-stage choice because it was ultimately rewarded; a planner switches, because the reward raises the value of the pink state, which is more reliably reached via the *other* first-stage option.

```mermaid
flowchart TD
    S0["Stage 1<br/>two Tibetan characters"] -->|"70% common"| SA["Green state<br/>two options"]
    S0 -->|"30% rare"| SB["Pink state<br/>two options"]
    SA --> R1{"Coin or zero"}
    SB --> R2{"Coin or zero"}
    R1 --> N["Stage 1 again:<br/>stay or switch?"]
    R2 --> N
```

**Environment.** 201 trials in three blocks of 67. First-stage transitions are fixed at 70/30 throughout. Each of the four second-stage options pays with its own probability, and those probabilities diffuse at every trial by independent Gaussian noise (mean 0, SD 0.025) with reflecting boundaries at 0.25 and 0.75. Participants were paid 20% of the displayed amount. Before scanning they were instructed that reward probabilities would change but transitions would not, told the general shape of the transition matrix without being told which option led where, and given 50 practice trials on a different stimulus set.

The authors state the diagnostic logic explicitly: simple reinforcement predicts only a main effect of reward, regardless of whether the reward followed a common or rare transition, whereas model-based evaluation predicts a crossover interaction, because a rare transition inverts the effect of the subsequent reward. The drifting payoffs are motivated as incentivising continued learning and because theory predicts change favours model-based evaluation. The instruction regime is the deliberate complement of an earlier study that minimised reward learning to isolate transition learning.

**Results.** Seventeen participants. Main effect of reward $p < 10^{-8}$; reward × transition interaction $p < 5\times10^{-5}$; no main effect of transition ($p = 0.5$). A hybrid model with a free mixing weight $w$ gave a median model-free weighting of 61%. Contrary to the authors' stated expectation, the ventral striatal BOLD prediction error reflected *both* model-free and model-based valuations, in proportions matching those that best explained each participant's choices — which they present as a challenge to the notion of a separate model-free learner.

**Replications and variants.** Simulation work showed that model-based planning confers no accuracy advantage in this version of the task, so the participant's incentive is close to orthogonal to the construct being measured; a redesigned variant restores the advantage.<sup><a name="cite_ref-16" href="#cite_note-16">[16]</a></sup> The task has been recast as a treasure-hunting cover story with planets and aliens and administered to language models by listing the previous days' travels in the prompt and asking which planet to board next; larger models are more model-based, and chain-of-thought and take-a-step-back prompting both increase model-basedness substantially.<sup><a name="cite_ref-10_1" href="#cite_note-10">[10]</a></sup>

---

## Restless four-armed bandit

**Question.** Whether exploratory and exploitative decisions recruit distinguishable neural substrates, studied within a single task under uniform conditions.<sup><a name="cite_ref-17_0" href="#cite_note-17">[17]</a></sup>

**Instructions.** Choose repeatedly among four slot machines. Each pays out points, which will be converted to money. The machines' average payoffs change over time, so a machine that was good earlier may not be good now; the only way to know what a machine currently pays is to play it.

**One trial.** Four coloured squares appear. The participant selects the green one within the choice deadline; the chosen square is highlighted; after a wait the payoff appears — 57 points. The other three machines reveal nothing. On the following trial the same four squares appear, their true means having each drifted slightly, and the participant must decide whether 57 was good enough to justify staying.

**Environment.** Fourteen participants during fMRI, with later implementations typically running 300 trials with a 1.5 s choice deadline, a 3 s wait and a 1 s payoff display.<sup><a name="cite_ref-18_0" href="#cite_note-18">[18]</a></sup> Payoffs are drawn from Gaussian distributions around four means that follow independent decaying random walks, so the environment is non-stationary and information decays: exploration is not optional but continuously required. Choices are labelled exploratory or exploitative post hoc using a fitted softmax model, and those labels become fMRI regressors.

**Results.** Frontopolar cortex and intraparietal sulcus were preferentially active during exploratory decisions. The authors also report a negative result about their own modelling: a variant with an explicit uncertainty bonus, implementing directed exploration, fitted with a negligible bonus, making it equivalent to plain softmax.

**Replications and variants.** A double-blind pharmacological study with L-DOPA and haloperidol used the same task in 31 participants across three sessions, fitting an extended Bayesian model with perseveration, directed and random exploration terms.<sup><a name="cite_ref-18_1" href="#cite_note-18">[18]</a></sup> A two-armed restless version with block switches every 18–22 trials and a confidence rating after each choice is used to measure metacognition,<sup><a name="cite_ref-19" href="#cite_note-19">[19]</a></sup> and has been run on language models by prompting them to report a confidence between 0 and 1 alongside each choice; only the strongest models tracked the switching arm successfully.<sup><a name="cite_ref-10_2" href="#cite_note-10">[10]</a></sup>

---

## The Horizon task

**Question.** Whether humans use two theoretically distinct exploration strategies — a directed strategy that biases choice toward information, and a random strategy in which decision noise produces exploration by chance — and whether both are under strategic control.<sup><a name="cite_ref-20_0" href="#cite_note-20">[20]</a></sup>

**Instructions.** You will play a series of short games with two slot machines. In each game the first four plays are chosen for you and you simply see what they paid. After that you make either one more choice, or six more, and you are told in advance which. Maximise your total.

**One trial.** A game opens with four forced outcomes displayed: machine J paid 15, machine F paid 37, machine F paid 28, machine J paid 11. The participant is told this is a six-choice game. F has the higher observed mean, so choosing F is exploitation; choosing J would be exploration. In the corresponding one-choice game with identical numbers, there is no future use for information, so any deviation toward J cannot be strategically motivated.

**Environment.** Two arms with stationary Gaussian reward distributions. The four forced plays are arranged either unequally — three observations from one arm and one from the other — or equally, two and two. In the unequal condition, choosing the less-observed arm on the first free choice counts as directed exploration; in the equal condition, choosing the arm with the lower observed mean counts as random exploration. The horizon manipulation is the whole design: information gained can be exploited over six subsequent choices but not over one, so it is valuable in one condition and worthless in the other. The forced-choice preamble fixes the participant's information state exactly, which is what makes the two exploration measures separable.

**Results.** Participants were both more information-seeking and noisier in the long-horizon condition, which the authors take as evidence that both strategies exist and are deployed adaptively.

**Replications and variants.** Developmental versions have been run in 149 participants aged 12 to 28.† Directed exploration in the task correlates with temporal discounting while random exploration does not.† The task has been administered to 35 language models as a casino prompt listing past payouts; most models achieved superhuman scores while showing little or no exploration, having reached high performance through exploitation alone.<sup><a name="cite_ref-10_3" href="#cite_note-10">[10]</a></sup>

---

## Patch-leaving foraging

**Question.** Whether humans track the opportunity cost of time as the Marginal Value Theorem requires, and how that estimate is learned.<sup><a name="cite_ref-21_0" href="#cite_note-21">[21]</a></sup>

**Instructions.** Harvest as many apples as you can. Each time you shake a tree you get some apples, but the tree gives less each time. You may leave for a fresh tree at any point, but travelling takes time, and your total time is limited.

**One trial.** A tree is on screen. The participant presses the harvest key: 9 apples. Again: 7 apples. Again: 6. The decision each time is whether the next expected yield still beats what a fresh tree would return after paying the travel delay. The participant presses the leave key; a travel animation runs for several seconds; a new tree appears with its yield freshly drawn.

**Environment.** Within-patch yields deplete exponentially, each successive harvest returning a fraction $\kappa$ of the last; the initial quality of each new tree and its depletion rate are drawn randomly. Environmental richness is manipulated by lengthening the travel delay between trees, by steepening the depletion rate, or by both at once, since either reduces the rate at which apples can be earned and so lowers the opportunity cost of time. Apples are converted to money at the end of the experiment. The Marginal Value Theorem<sup><a name="cite_ref-22" href="#cite_note-22">[22]</a></sup> gives the reward-rate-maximising policy as a threshold rule: with $\rho$ the long-run average rate of the environment,

```math
\rho = \frac{\sum r - \sum c}{T}, \qquad \text{leave when } r(t) = \rho^{*}.
```

The measured quantity is therefore not the score but the signed deviation of the observed exit threshold from $`\rho^{*}`$, which converts behaviour into an error with a sign and a magnitude.

**Results.** Participants harvested to lower thresholds in poorer environments, the direction the theorem predicts. Against the optimal threshold there was a general tendency to overharvest — to stay too long — but this reached significance only in the long-travel-time condition ($t_9 = -2.3$, $p = .045$; all other environments $p > .1$), so the bias is weaker in this dataset than the foraging literature's steady-state results might suggest. The paper's main positive result is about mechanism: trial-by-trial decisions were better explained by an MVT threshold-learning rule, in which the threshold is estimated as a running average of previous rewards, than by temporal-difference learning.

**Replications and variants.** A later study adapted the task in collaboration with Constantino and states its parameters in full: four environments crossing travel time (6 s or 12 s) with depletion rate (0.88 or 0.94 times the previous reward), each block lasting 6.5 minutes with travel time and depletion held constant within a block and block order randomised.<sup><a name="cite_ref-56_1" href="#cite_note-56">[56]</a></sup> An effort-foraging variant makes the travel requirement either cognitively or physically demanding and reads the subjective cost of effort off the shift in exit threshold, finding the two costs positively correlated within individuals.<sup><a name="cite_ref-23" href="#cite_note-23">[23]</a></sup> Related sequential-search designs cast the same problem as an information-seeking task with a shortening horizon.†

---

## Monetary Incentive Delay

**Question.** Whether the anticipation of an incentive and the receipt of that incentive engage different brain regions — an operationalisation closely tied to the [[Wanting and Liking]] distinction.<sup><a name="cite_ref-24_0" href="#cite_note-24">[24]</a></sup>

**Instructions.** A symbol will tell you whether the coming trial is one where you can win money, one where you can lose money, or one worth nothing. After a pause, a target will flash. Press the button as fast as you can while the target is on screen. If you are fast enough you win the amount, or avoid losing it.

**One trial.** A cue appears for 250 ms: a circle with one horizontal line, signalling a small potential gain. The screen goes blank for a variable anticipatory delay of about 2–2.5 s. The target flashes for a few hundred milliseconds; the participant presses. Feedback follows: "+$0.20. Total: $4.60."

**Environment.** Trials run about 6 s each with no pauses between them, which the authors state is intended to maximise engagement and minimise distraction.<sup><a name="cite_ref-25" href="#cite_note-25">[25]</a></sup> Cue types cross valence (gain, loss, neutral) with magnitude, the original contrasts including large ($`+\$5.00`$) against small ($`+\$0.20`$) gains and the corresponding losses.<sup><a name="cite_ref-26" href="#cite_note-26">[26]</a></sup> In standard implementations target duration is adapted online from a pre-scan reaction-time assessment so that each participant succeeds on roughly two-thirds of trials, which equates difficulty and keeps earnings comparable across people. The adaptive staircase is sufficiently canonical that published variants describe themselves by departing from it.<sup><a name="cite_ref-57" href="#cite_note-57">[57]</a></sup> The temporal separation of cue, delay, target and outcome is the design's entire purpose: it allows anticipation-related and outcome-related activity to be modelled as separate regressors.

**Results.** Anticipation of increasing monetary reward selectively recruited nucleus accumbens, while anticipation of increasing punishment did not; anticipation of both rewards and punishments activated a different region. The task became the standard instrument for reward processing in psychiatric neuroimaging.

**Replications and variants.** A meta-analysis across many MID studies reported accumbens activity during both anticipation and outcome stages, complicating the original localisation.<sup><a name="cite_ref-27" href="#cite_note-27">[27]</a></sup> Electrophysiological analogues decompose the anticipatory, target and outcome components in EEG.† No language-model version exists, the task depending on reaction time rather than choice.

---

## Effort Expenditure for Rewards Task

**Question.** Whether anhedonia in depression reflects impaired reward *motivation* rather than impaired hedonic capacity, and whether this can be measured behaviourally rather than by self-report.<sup><a name="cite_ref-28_0" href="#cite_note-28">[28]</a></sup>

**Instructions.** On each trial you choose between an easy task and a hard task. The easy task is worth a fixed \$1; the hard task is worth more, and you will be shown how much. You will also be told how likely it is that this trial will actually be paid out. Completing the task you choose makes you eligible; you are paid for a random subset of the trials you win.

**One trial.** The screen announces a 50% probability trial, hard-task value \$3.14. The participant selects "hard", then makes 100 button presses with the little finger of the non-dominant hand within 21 s. The bar fills in time — success. The trial is then resolved by the probability draw: this one is a win, so \$3.14 is banked for possible payment. Choosing "easy" would have required 30 presses with the dominant index finger in 7 s for \$1.

**Environment.** Hard-task values range from \$1.24 to \$4.30 while the easy task is fixed at \$1; win probabilities are typically 12%, 50% or 88%, displayed before each choice. The original study ran participants for a fixed 20 minutes, yielding roughly 47–69 trials, with 61 undergraduates. Crossing effort against magnitude against probability is what allows a subjective-value surface to be fitted rather than a single willingness score.

**Results.** Increases in reward magnitude, probability and expected value all predicted hard-task choices, and higher trait anhedonia predicted an overall reduced likelihood of choosing the hard task ($b = -0.015$, $p < .005$). The effect was concentrated where the authors predicted it: anhedonia predicted hard-task choices at the 12% ($b = -0.035$) and 50% ($b = -0.027$) probability levels but not at 88% ($p$ ns), and a three-way interaction placed the strongest effect on trials combining maximal uncertainty (50%) with hard-task values above \$3.50. Maximum possible earnings were about \$16.

**Replications and variants.** A randomised comparison of monetary against point-based rewards in 233 clinical-high-risk individuals and 157 controls found greater effort under money ($b = 0.13$, $p = 0.018$), with no interaction with diagnostic status; the authors concluded that point-based rewards merit further study as a scalable substitute.<sup><a name="cite_ref-29" href="#cite_note-29">[29]</a></sup> Grip-force and cognitive-effort analogues replace button pressing with sustained physical or working-memory load.†

---

## Probabilistic Reward Task

**Question.** Whether anhedonia can be operationalised as reduced reward responsiveness — the propensity to modulate behaviour as a function of reinforcement history — within a signal-detection framework rather than by report.<sup><a name="cite_ref-30_0" href="#cite_note-30">[30]</a></sup>

**Instructions.** A cartoon face will appear without a mouth. A mouth will then flash briefly; decide whether it was the short one or the long one, and press the corresponding key. You can earn money for correct answers. Try to win as much as you can.

**One trial.** The mouthless face appears. A mouth flashes for 100 ms — it is the 11.5 mm version, though at that exposure the two lengths are hard to tell apart. The participant presses the "short" key. The screen displays a message announcing a five-cent gain. On the next trial the participant again judges "short", correctly, and this time nothing is displayed. The participant is not told that short-mouth correct responses are rewarded three times as often as long-mouth correct responses.

**Environment.** Two blocks of 100 trials. The two mouth lengths (11.5 mm and 13 mm) and the 100 ms exposure are chosen to place the discrimination near threshold. Both stimuli occur equally often, but correct identifications of one — the "rich" stimulus, counterbalanced across participants — are reinforced on a 3:1 schedule relative to the "lean" stimulus, with a fixed total of 40 rewards per block. The dependent variable is the response bias computed from signal-detection formulae, with discriminability retained as a control.

The participant is instructed to maximise reward, but the measured quantity is a bias they are not told about and generally cannot report, which makes the measure difficult to strategise or fake.

**Results.** Across 62 participants the asymmetric schedule produced a systematic preference for identifying the more frequently rewarded stimulus. Participants with elevated depressive symptoms (Beck Depression Inventory ≥ 16) failed to develop that bias, and impaired reward responsiveness predicted higher anhedonic symptoms one month later, after controlling for general negative affectivity. The task is listed in the NIH RDoC matrix as a validated measure of reward learning.

**Replications and variants.** The task is a modification of a signal-detection paradigm developed by Tripp and Alsop to measure reward sensitivity in children with attention deficit hyperactivity disorder.† It has been adapted for rodents and for EEG, and is used as an outcome measure in pharmacological trials.†

---

## Iowa Gambling Task

**Question.** Whether patients with ventromedial prefrontal damage, whose real-life decision making is severely impaired but who score normally on conventional neuropsychological tests, are insensitive to future consequences, and whether that insensitivity can be captured in the laboratory.<sup><a name="cite_ref-31_0" href="#cite_note-31">[31]</a></sup>

**Instructions.** You are given a loan of \$2,000. In front of you are four decks. Turn cards from any deck you like, one at a time. Each card wins you money, and some cards also carry a penalty. Some decks are better than others. Try to win as much as possible and avoid losing. You will not be told how many cards you will turn.

**One trial.** The participant turns a card from deck B. The screen reports a gain of \$100 — the largest per-card gain available. Deck B keeps paying \$100 with no penalty for several turns, and then one card returns \$100 together with a penalty of \$1,250. The net return from deck B over ten cards is negative, but this only becomes apparent across many trials, and no trial announces it.

**Environment.** Forty cards per deck on a preprogrammed schedule. Decks A and B pay \$100 per card, decks C and D pay \$50. A and B are equivalent in long-run net loss but differ in penalty structure — A delivers frequent smaller penalties, B a single large \$1,250 penalty per ten cards; C and D are likewise equivalent in long-run net gain, with C the frequent-penalty deck and D the infrequent one. The \$50 decks therefore yield a net gain and the \$100 decks a net loss. Conventionally 100 trials. Withholding the trial count prevents backward-induction strategies and preserves uncertainty about the horizon. The conventional index is the net number of advantageous minus disadvantageous selections, usually reported in blocks of 20.

**Results.** Patients with ventromedial prefrontal lesions continued to prefer the \$100 decks, while controls shifted toward the \$50 decks — a laboratory analogue of the patients' real-world behaviour despite intact conventional test scores. Because penalty frequency and penalty magnitude are crossed across the four decks, a preference for any single deck is ambiguous between reward sensitivity and punishment insensitivity, which is why the conventional index aggregates the two advantageous decks.

**Replications and variants.** Substituting real money for the original facsimile money produced no significant difference in performance, though the facsimile condition showed a wider range.<sup><a name="cite_ref-32" href="#cite_note-32">[32]</a></sup> Instructional variation, by contrast, does change performance.<sup><a name="cite_ref-33" href="#cite_note-33">[33]</a></sup> The task's test–retest reliability is modest, which limits its use as an individual-difference measure — an instance of the general tension whereby tasks selected for robust group effects tend to minimise the between-participant variance that reliability requires.<sup><a name="cite_ref-34" href="#cite_note-34">[34]</a></sup> Text versions have been administered to language models.†

---

## Balloon Analogue Risk Task

**Question.** Whether risk propensity can be measured behaviourally in a way that correlates with self-reported real-world risk behaviour.<sup><a name="cite_ref-35_0" href="#cite_note-35">[35]</a></sup>

**Instructions.** You will see a series of balloons. Each pump earns you money, which goes into a temporary bank. You can stop and collect the temporary bank at any time. But if the balloon bursts before you collect, you lose everything in that balloon's bank.

**One trial.** A small balloon appears. The participant clicks pump: the balloon grows, and 5 cents enters the temporary bank. Pump: 10 cents. Pump: 15 cents. At the eighth pump the balloon bursts; the temporary bank is wiped and the next balloon appears. On the following balloon the participant collects at pump six, banking 30 cents permanently.

**Environment.** In the original, three balloon types differ in their burst hazard, with the probability of bursting on a given pump beginning at 1/128, 1/32 and 1/8 respectively and rising with each pump so that every balloon has a bounded maximum. Fifteen balloons per type in the original; ten per type in reduced implementations. The per-pump amount is small — on the order of a few cents — though the exact figure is stated here from convention rather than verified.† The standard index is the average number of pumps on balloons that did not burst — a necessary restriction, since burst trials are censored at the participant's own threshold, but one that couples the measure to the burst distribution.

**Results.** Pump counts correlated with self-report measures of risk-related constructs and with the self-reported occurrence of real-world risk behaviours, which is the validity claim on which the task's adoption rests.

**Replications and variants.** Automatic and sequential variants control for the feedback-learning component.† The task has been given to language models as a text prompt listing previous balloons and their outcomes; models clustered at the extremes, either never inflating or always inflating, and all tested models performed poorly relative to humans.<sup><a name="cite_ref-10_4" href="#cite_note-10">[10]</a></sup>

---

## The momentary happiness probe task

**Question.** How momentary subjective wellbeing is constructed from the events of a scored task — specifically, whether it tracks cumulative earnings or instead the recent history of expectations and prediction errors.<sup><a name="cite_ref-36_0" href="#cite_note-36">[36]</a></sup>

**Instructions.** On each trial you will choose between a certain amount of money and a gamble between two amounts. Sometimes you will be asked how happy you feel at that moment; answer using the slider.

**One trial.** The screen offers a certain £0.50 against a gamble paying either £2.00 or £0.00 with equal probability. The participant selects the gamble; the wheel resolves to £0.00. Two trials later the probe appears: "How happy are you at this moment?" with a rating scale. The model's claim is that the answer depends not on the running total but on the expected value that was in play and the negative prediction error just experienced.

**Environment.** Mixed blocks of gain trials, loss trials and mixed trials, with certain amounts and gamble outcomes varied so as to decorrelate expected value from realised outcome. In the laboratory version participants completed 30 choice trials with 12 happiness probes per play; a smartphone replication gathered 18,420 participants. The authors state that the task version used allowed the effects of expectations at choice and at outcome to be dissociated, and permitted a stringent test in which the prediction-error term is decomposed into rewards and expectations separately. The fitted model weights recent certain rewards, gamble expected values and gamble prediction errors with exponential decay:

```math
\text{Happiness}(t) = w_0 + w_1\!\!\sum_{j=1}^{t}\gamma^{\,t-j}CR_j + w_2\!\!\sum_{j=1}^{t}\gamma^{\,t-j}EV_j + w_3\!\!\sum_{j=1}^{t}\gamma^{\,t-j}RPE_j
```

with all three weights positive. The same parameterisation — a baseline $w_0$, weights on certain rewards, expected values and prediction errors, and a forgetting factor $\gamma$ — is implemented as the `rdt_happiness` model in the hBayesDM package.<sup><a name="cite_ref-55_1" href="#cite_note-55">[55]</a></sup>

**Results.** Momentary happiness was explained not by current task earnings but by the combined influence of recent reward expectations and the prediction errors arising from them. The same quantities accounted for task-dependent striatal activity. Expectations had a positive effect on happiness even on trials where outcomes were never revealed, $t(20) = 2.8$, $P = 0.011$. See [[Theories of Mood]] and [[Dynamical Valence]].

**Replications and variants.** The authors' released task code carries a note bearing directly on whether the score has to be money: payment for performance is stated to be unnecessary for the reported effects, and anonymous participants playing for points on their smartphones produced the same results. A later design made reward probability independent of reward magnitude, so that maximising cumulative reward genuinely requires learning; there, mood tracked probability and probability prediction errors rather than reward, in contrast to the risky-choice versions where no learning was required.<sup><a name="cite_ref-37" href="#cite_note-37">[37]</a></sup> Related work extends the same probe method to self-esteem and to social contexts.†

---

## Instrumental conditioning with primary reward

**Question.** Whether the actor–critic decomposition of reinforcement learning maps onto striatal anatomy, with ventral striatum acting as the critic that learns to predict future reward and dorsal striatum as the actor that maintains action–outcome associations.<sup><a name="cite_ref-38_0" href="#cite_note-38">[38]</a></sup>

**Instructions.** In the instrumental session: a cue will appear; choose one of two actions. One action is more likely than the other to deliver fruit juice; otherwise you receive a tasteless solution. In the Pavlovian session: a cue will appear and a taste will follow, and your response does not determine which.

**One trial.** A cue appears. The participant selects the high-probability action. After a delay, a small volume of fruit juice is delivered through a tube into the mouth. On another trial the same action yields the tasteless control solution instead. Pleasantness ratings taken before and after each session confirmed that participants found the fruit juice significantly more pleasant than the tasteless solution ($P < 0.001$).

**Environment.** Action–outcome contingencies are probabilistic, so the instrumental measure is the proportion of high- versus low-probability actions chosen. The critical manipulation is running an instrumental and a Pavlovian conditioning session, so that the difference between conditions is whether the participant's response determines the outcome. Prediction-error regressors derived from a temporal-difference model are then tested against BOLD activity in both.

**Results.** Reward prediction-error responses appeared in ventral striatum during both Pavlovian conditioning (bilateral ventral putamen) and instrumental conditioning (nucleus accumbens), as a critic should. The authors conclude that the contributions of ventral and dorsal striatum are partly dissociable, with the ventral region corresponding to the critic and the dorsal region to the actor. The underlying dopaminergic prediction-error signal had earlier been characterised in monkeys working for juice.<sup><a name="cite_ref-39" href="#cite_note-39">[39]</a></sup>

**Replications and variants.** Devaluation by feeding participants to satiety on one outcome is used to test whether the same signals persist when the primary reward loses value.† No language-model analogue is possible in any direct sense, the outcome being a consumable.

---

## Aversive learning and pain avoidance

**Question.** Whether temporal-difference accounts extend to aversive outcomes, including higher-order conditioning in which one cue's prediction is revised by a second.<sup><a name="cite_ref-40_0" href="#cite_note-40">[40]</a></sup>

**Instructions.** You will see a sequence of two images, then receive a painful heat stimulus of either high or low intensity. The images carry information about how painful the stimulus will be.

**One trial.** The first cue appears — the one usually followed by high pain. Two seconds later the second cue appears, and it is the one usually followed by *low* pain, revising the expectation downward. The low-intensity stimulus is then delivered. The model's prediction is that the moment of the second cue carries a positive, relief-signed prediction error even though no outcome has yet occurred, and the design exists to make that moment identifiable.

**Environment.** Cue pairs are arranged so that second cues sometimes confirm and sometimes contradict the expectation set by the first, which is what generates higher-order prediction errors at the moment of the second cue rather than only at outcome. The specific sequence frequencies, and the procedure for calibrating individual pain intensities, are described here from the general conventions of the paradigm and were not verified against the original methods section.†

**Results.** Prediction-error signals consistent with temporal-difference learning appeared in ventral striatum and anterior insula on the aversive side, extending the account beyond appetitive reward.

**Replications and variants.** A companion study conditioned participants to cues predicting *relief* from tonic thermal pain, which motivational opponency theory treats as rewarding, and found appetitive and aversive prediction errors co-expressed in anatomically dissociable regions.<sup><a name="cite_ref-41" href="#cite_note-41">[41]</a></sup> See [[Psychophysics of Pain]] and [[Asymmetries in Valence]]. Among the paradigms in this article these are the ones whose outcome scale plausibly possesses a psychologically real neutral point rather than an origin fixed by the experimenter's choice of starting balance; see [[Ordered Algebraic Structures in Measurement Theory]].

---

## Ultimatum game

**Question.** Whether bargaining behaviour conforms to payoff maximisation, or whether something else — fairness, or anticipated retaliation — enters the quantity people are maximising.<sup><a name="cite_ref-42_0" href="#cite_note-42">[42]</a></sup>

**Instructions.** You and another participant must divide a sum of money. One of you proposes a split; the other either accepts it, in which case the split stands, or rejects it, in which case neither of you receives anything. There is only one round.

**One trial.** The responder is shown an offer: the proposer takes 9 of 10 units and offers 1. Accepting yields 1 unit; rejecting yields 0. Payoff maximisation requires acceptance. Many responders reject.

**Environment.** The original study ran both "easy" games, in which a given amount is divided, and "complicated" games, in which players allocate a bundle of black and white chips valued differently by the two players. A further design examined how a subject's demands as player 1 relate to their acceptance decisions as player 2. Anonymity, one-shot play and the absence of future interaction are essential, since repeated play permits reputational explanations that require no modification of the objective function.

**Results.** Proposers commonly offered close to an even split and responders frequently rejected low offers at cost to themselves, contradicting the subgame-perfect prediction of a minimal offer accepted.

**Replications and variants.** The neural correlates of unfair-offer rejection have been studied with fMRI, implicating anterior insula activity in rejection.† Cross-cultural replication across fifteen small-scale societies found substantial variation in offers and rejection thresholds.† Language models have been run through ultimatum and other repeated games,† and separately through revealed-preference tests of whether their budgetary choices satisfy utility-maximisation axioms.<sup><a name="cite_ref-43" href="#cite_note-43">[43]</a></sup>

---

## Trust game

**Question.** Whether unconditional trust and reciprocity exist as motives in their own right, separable from calculated self-interest.<sup><a name="cite_ref-44_0" href="#cite_note-44">[44]</a></sup>

**Instructions.** You are given \$10. You may send any part of it to an anonymous counterpart in another room. Whatever you send will be tripled on arrival. Your counterpart may then return any part of what they receive, or nothing. You will never learn their identity.

**One trial.** The investor sends \$5, keeping \$5. The trustee receives \$15 and returns \$7. Final payoffs are \$12 and \$8. Backward induction predicts that a self-interested trustee returns nothing and a self-interested investor therefore sends nothing.

**Environment.** One-shot, double-blind, with an explicit protocol ensuring that neither the counterpart nor the experimenter can link decisions to individuals. A second "social history" treatment recruits a fresh cohort and gives them a summary of the earlier cohort's decisions as part of their instructions, testing whether behaviour is sustained by expectations about others rather than by a stable disposition. The design explicitly controls for repeat-game reputation effects, contractual precommitment and punishment threats, which is what licenses reading the residual as reciprocity.

**Results.** In the no-history treatment (32 pairs), 30 of 32 investors sent a positive amount, averaging \$5.16 of the \$10 endowment, against a subgame-perfect prediction of zero. Trustees returned non-trivial amounts, but the average payback was \$4.56 — less than the average sent, so investors lost money on average even though returns correlated with amounts sent. The social-history treatment (28 pairs) gave a new cohort a summary of the first treatment's results as part of their instructions and strengthened the relationship between trust and reciprocity.

**Replications and variants.** Triadic designs add dictator-game controls to separate trust from unconditional altruism.† Neuroeconomic versions with repeated play examine reputation formation.†

---

## The Justice Game

**Question.** Whether emotion enters the objective function independently of reward — specifically, whether people learn from *emotion* prediction errors as well as reward prediction errors when choosing how to respond to unfairness.<sup><a name="cite_ref-45_0" href="#cite_note-45">[45]</a></sup>

**Instructions.** You will receive offers from other players dividing a sum of money. On each trial you will be shown two of four possible responses, drawn at random, and must choose between them. You may be able to accept the offer, punish the proposer by reducing them to your level, compensate yourself by raising yourself to theirs, or reverse the two payoffs.

**One trial.** The offer is 8 to the proposer and 2 to the responder. The two options presented on this trial are "accept" and "punish". Accepting leaves the responder with 2; punishing reduces the proposer to 2 as well, leaving the responder with 2. The monetary outcome is identical, so the choice reveals something other than money. On another trial the pair drawn is "compensate" and "reverse", which are likewise payout-matched to each other.

**Environment.** Because the available pair is drawn unpredictably, final monetary outcomes are decoupled from the offer itself; and because accept/punish and compensate/reverse are payout-matched within pairs, the design isolates emotional evaluation above monetary value. Participants also report their emotional state, which permits fitting a model in which the discrepancy between expected and experienced emotion drives learning.

**Results.** Emotion prediction errors predicted subsequent choices over and above reward prediction errors, supporting a model in which social behaviour is guided partly by learning to manage one's own affective states.

**Replications and variants.** The design belongs to a broader programme treating affect as a learned currency rather than a by-product; related paradigms probe emotion inference and expectation in social exchange.†

---

## Decisions from experience

**Question.** Whether risky choice obeys the same principles when probabilities are learned by sampling as when they are stated — in particular whether rare events are overweighted, as prospect theory holds, or underweighted.<sup><a name="cite_ref-46_0" href="#cite_note-46">[46]</a></sup>

**Instructions.** Two buttons are on screen. You may click either as often as you like to see what it would pay; nothing you see during this stage counts. When you feel you know enough, indicate which button you want to play for real.

**One trial.** The participant clicks the left button ten times, seeing 3 each time, then the right button ten times, seeing 4 on nine occasions and 0 on one. In the described version of the same problem the participant would instead be told "4 with probability 0.8, otherwise 0" against "3 for sure". Having sampled, most participants choose the risky option; having been told, most do not.

**Environment.** Pairs of gambles are chosen so that the described and experienced versions are formally identical. Sampling is free and terminated by the participant, which means the number of draws is itself a dependent variable and the observed frequencies need not match the generating probabilities.

**Results.** Choices from experience behaved as if rare events were underweighted, the opposite of the description-based pattern, leading the authors to call for separate theories of risky choice for the two modes.

**Replications and variants.** A reanalysis attributed most of the reversal to sampling error rather than psychological reweighting: with small samples the binomial distribution makes under-sampling of a rare event more likely than over-sampling.<sup><a name="cite_ref-47" href="#cite_note-47">[47]</a></sup> Later work reports that the gap survives controls for sample bias, and the dispute remains open.† Language-model agents have been run through decisions-from-experience paradigms and compared with human choice patterns.† A separate temporal-discounting instrument, presenting sequences of choices between smaller-sooner and larger-later amounts, characterises the shape of the objective function in the same spirit;<sup><a name="cite_ref-48" href="#cite_note-48">[48]</a></sup> it has been administered to 35 language models, whose discounting ranged from myopic to far-sighted with no consistent pattern.<sup><a name="cite_ref-10_5" href="#cite_note-10">[10]</a></sup>

---

## Token reinforcement in chimpanzees

**Question.** Whether an arbitrary object with no intrinsic value can sustain instrumental behaviour, and under what conditions it fails to.<sup><a name="cite_ref-49_0" href="#cite_note-49">[49]</a></sup>

**Instructions.** Not applicable; the animal is shaped through successive stages. First the token is exchanged for food by the experimenter, then the animal learns to insert tokens into a vending apparatus, then to work for tokens.

**One trial.** The chimpanzee is presented with a weighted handle. It pulls against the load; a poker chip is delivered. The animal carries the chip to the vending machine, inserts it, and receives a grape. In a comparison condition the same handle delivers a grape directly.

**Environment.** Different token colours were exchangeable for different commodities — grapes, water, or nothing — allowing the reinforcing power of a token to be traced to what it purchased. Work requirement was manipulated by increasing the weight the animal had to lift. A delay could be imposed between earning tokens and being permitted to exchange them.

**Results.** For all but one subject there was essentially no difference between token-maintained and food-maintained performance on the weight-lifting schedule. The critical control is that metal tokens which could not be exchanged for food did not acquire reinforcing functions.<sup><a name="cite_ref-50_0" href="#cite_note-50">[50]</a></sup>

**Replications and variants.** A companion study compared tokens with raisins and seeds across several arrangements including a two-position discrimination task.<sup><a name="cite_ref-51" href="#cite_note-51">[51]</a></sup> The line of work developed into token economies in applied behaviour analysis and into a substantial comparative literature across species.<sup><a name="cite_ref-50_1" href="#cite_note-50">[50]</a></sup>

---

## Implementations and code

Most of these paradigms exist as runnable code, but with an important qualification: with few exceptions the public repositories are third-party reimplementations rather than the original authors' programs. Parameter fidelity to the source paper varies and should be checked case by case. Several widely used tasks are distributed only through commercial platforms (the Millisecond Inquisit Task Library, for instance) or not at all, and for the tasks requiring gustometers, thermal stimulators or MRI triggers the "environment" is inseparable from laboratory hardware.

| Task | Implementation | Platform | Link |
|---|---|---|---|
| Space Fortress | OpenAI Gym environment wrapping the C implementation by Shawn Betts and Ryan Hope, released with an RL benchmark paper<sup><a name="cite_ref-52" href="#cite_note-52">[52]</a></sup> | Python / Gym | [agakshat/spacefortress](https://github.com/agakshat/spacefortress) |
| Two-step task | Documented module with interactive participant instructions and example analysis code, released with a methods paper<sup><a name="cite_ref-53" href="#cite_note-53">[53]</a></sup> | jsPsych | [kinleyid/jspsych-2st](https://github.com/kinleyid/jspsych-2st) |
| Two-step task | Space-themed version in the Niv lab task collection | jsPsych | [nivlab/jspsych-demos](https://github.com/nivlab/jspsych-demos) |
| Two-step task | MATLAB/Psychtoolbox adaptations with spaceship and slot-machine stimuli, food and money blocks | Psychtoolbox | [alexdsbreslav/spaceship_two_step_task_AN](https://github.com/alexdsbreslav/spaceship_two_step_task_AN) (author permission requested) |
| Horizon task | Implementation in the Niv lab collection; used and adapted in subsequent published work | jsPsych | [nivlab/jspsych-demos](https://nivlab.github.io/jspsych-demos/) |
| Bandits, reversal learning, Pavlovian go/no-go, risk-sensitive learning | Niv lab collection, each with live demo and source | jsPsych | [nivlab/jspsych-demos](https://nivlab.github.io/jspsych-demos/) |
| Balloon Analogue Risk Task | Official contributed plugin | jsPsych | [jspsych/jspsych-contrib](https://github.com/jspsych/jspsych-contrib) (`bart`) |
| Balloon Analogue Risk Task | Standalone 90-trial version citing Lejuez et al. | PsychoPy | [hsx1/bart_task](https://github.com/hsx1/bart_task) |
| Balloon Analogue Risk Task | Self-contained experiment file | OpenSesame | [imnotamember/BART-OpenSesame](https://github.com/imnotamember/BART-OpenSesame) |
| Balloon Analogue Risk Task | Source and downloadable zip | PsyToolkit | [psytoolkit.org/experiment-library/bart.html](https://www.psytoolkit.org/experiment-library/bart.html) |
| Iowa Gambling Task | Experiment-library implementation | PsyToolkit | [psytoolkit.org/experiment-library/igt.html](https://www.psytoolkit.org/experiment-library/igt.html) |
| Iowa Gambling Task | Web implementation with live demo | JavaScript | [bdm4/Iowa-Gambling-Task](https://github.com/bdm4/Iowa-Gambling-Task) |
| Probabilistic Reward Task | Implementation citing Pizzagalli, Jahn & O'Shea (2005) | jsPsych | [UWCATS/prt-cognition](https://github.com/UWCATS/prt-cognition) |
| EEfRT | Reimplementation citing Treadway et al. (2009) | PsychoPy | [bizerkmaverick/EEfRT-9-9-16](https://github.com/bizerkmaverick/EEfRT-9-9-16) |
| EEfRT | Configurable version with YAML trial specs and simulation mode | PsychoPy / PsyFlow | [TaskBeacon/T000019-eefrt](https://github.com/TaskBeacon/T000019-eefrt) |
| Ultimatum, trust, public-goods and dictator games | The standard open-source platform for interactive economic experiments<sup><a name="cite_ref-54" href="#cite_note-54">[54]</a></sup>; sample apps ship with the framework | oTree (Python/Django) | [oTree-org/oTree](https://github.com/oTree-org/oTree) |
| Horizon, two-step, restless bandit, instrumental learning, BART, temporal discounting, probabilistic reasoning | Text-prompt versions for language models, with the exact prompts used | Python | [juliancodaforno/CogBench](https://github.com/juliancodaforno/CogBench)<sup><a name="cite_ref-10_6" href="#cite_note-10">[10]</a></sup> |
| Monetary Incentive Delay | Open-source fMRI paradigm with command-line configuration | Python / PsychoPy | [da-wi/mid_fmri_task](https://github.com/da-wi/mid_fmri_task) |
| Monetary Incentive Delay | Variant using fixed difficulty levels instead of the usual adaptive staircase | PsychoPy | [HAPNlab/mid-task-deterministic](https://github.com/HAPNlab/mid-task-deterministic) |
| Slips-of-action | Port of de Wit's Simplified Fabulous Fruit Game (2019 manual), in both online and MR versions, with documented block structure and scoring | jsPsych and PsychoPy | [LabNeuroCogDevel/slipstask](https://github.com/LabNeuroCogDevel/slipstask) |
| Momentary happiness probe task | The original authors' code, using the Cogent 2000 toolbox; 150 trials after instructions and practice | MATLAB | [RutledgeLab/Rutledge-happiness-task](https://github.com/RutledgeLab/Rutledge-happiness-task) |
| Model fitting rather than task presentation: IGT, BART, two-step, Probabilistic Selection, risky-decision (happiness) task, Wisconsin Card Sorting | Hierarchical Bayesian model implementations in Stan, with example datasets<sup><a name="cite_ref-55" href="#cite_note-55">[55]</a></sup> | R / Python | [CCS-Lab/hBayesDM](https://github.com/CCS-Lab/hBayesDM) |

Only one entry in the table is the original authors' own program: the Rutledge happiness task. The slips-of-action port is derived from a task manual circulated by the original author, which places it closer to the source than the rest. No public implementation was located for the Weather Prediction Task, nor for Constantino and Daw's patch-foraging code, though later collaborations with that author have published their parameters.<sup><a name="cite_ref-56_0" href="#cite_note-56">[56]</a></sup> Unrelated human foraging tasks are available in PsychoPy.† For the primary-reward paradigms — juice instrumental conditioning, thermal pain avoidance — and for the chimpanzee token studies, no software environment exists in the relevant sense.

## See also

- [[Wanting and Liking]]
- [[Operationalizations of Liking and Wanting]]
- [[Reward Brain Areas]]
- [[Theories of Mood]]
- [[Dynamical Valence]]
- [[Common Neuroeconomic Currency]]
- [[Asymmetries in Valence]]
- [[Ordered Algebraic Structures in Measurement Theory]]
- [[Introspection in Large Language Models]]
- Reinforcement learning ([Scholarpedia](http://www.scholarpedia.org/article/Reinforcement_learning))

## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Donchin, E. (1989). The Learning Strategies Project: Introductory remarks. *Acta Psychologica*, 71, 1–15. †Page range not verified.
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2_0)*</sup> Mané, A., & Donchin, E. (1989). The Space Fortress game. *Acta Psychologica*, 71, 17–22.
3. <a name="cite_note-3" href="#cite_ref-3">^</a> Boot, W. R., et al. (2010). Transfer of skill engendered by complex task training under conditions of variable priority. *Acta Psychologica*. †Author list and pagination not verified.
4. <a name="cite_note-4" href="#cite_ref-4">^</a> Performance gains from directed training do not transfer to untrained tasks. *Acta Psychologica* (2011). †Author list not verified; indexed at PMID 22133724.
5. <a name="cite_note-5">^</a> <sup>*[a](#cite_ref-5_0)* *[b](#cite_ref-5_1)*</sup> Knowlton, B. J., Squire, L. R., & Gluck, M. A. (1994). Probabilistic classification learning in amnesia. *Learning & Memory*, 1, 106–120.
6. <a name="cite_note-6">^</a> <sup>*[a](#cite_ref-6)* *[b](#cite_ref-6b)*</sup> Task parameters as tabulated in later replications and secondary descriptions; the ~67% ceiling for the original version is reported in Hopkins, R. O., et al., *Neuropsychologia* (2004). †Full citation not verified.
7. <a name="cite_note-7" href="#cite_ref-7">^</a> Gluck, M. A., Shohamy, D., & Myers, C. (2002). How do people solve the "weather prediction" task? Individual variability in strategies for probabilistic category learning. *Learning & Memory*, 9, 408–418. †Pagination not verified.
8. <a name="cite_note-8">^</a> <sup>*[a](#cite_ref-8_0)*</sup> Frank, M. J., Seeberger, L. C., & O'Reilly, R. C. (2004). By carrot or by stick: Cognitive reinforcement learning in parkinsonism. *Science*. DOI: 10.1126/science.1102941. †Volume 306, pages 1940–1943, not independently verified.
9. <a name="cite_note-9">^</a> <sup>*[a](#cite_ref-9_0)*</sup> Lefebvre, G., Lebreton, M., Meyniel, F., Bourgeois-Gironde, S., & Palminteri, S. (2017). Behavioural and neural characterization of optimistic reinforcement learning. *Nature Human Behaviour*, 1, 0067.
10. <a name="cite_note-10">^</a> <sup>*[a](#cite_ref-10_0)* *[b](#cite_ref-10_1)* *[c](#cite_ref-10_2)* *[d](#cite_ref-10_3)* *[e](#cite_ref-10_4)* *[f](#cite_ref-10_5)* *[g](#cite_ref-10_6)*</sup> Coda-Forno, J., Binz, M., Wang, J. X., & Schulz, E. (2024). CogBench: a large language model walks into a psychology lab. arXiv:2402.18225. Preprint.
11. <a name="cite_note-11">^</a> <sup>*[a](#cite_ref-11_0)*</sup> de Wit, S., et al. (2007; 2012). The Fabulous Fruit Game and the slips-of-action test. †Specific articles and pagination not verified; procedure reconstructed from secondary descriptions.
12. <a name="cite_note-12" href="#cite_ref-12">^</a> Procedural details as described in *eNeuro*, 5(4), ENEURO.0240-18.2018, and in *Frontiers in Aging Neuroscience*, 13, 734807 (2021).
13. <a name="cite_note-13" href="#cite_ref-13">^</a> Pool, E. R., et al. Shifting the balance between goals and habits: Five failures in experimental habit formation. *Journal of Experimental Psychology: General*. †Author list, year and pagination not verified.
14. <a name="cite_note-14" href="#cite_ref-14">^</a> Watson, P., et al. (2022). Investigating habits in humans with a symmetrical outcome-revaluation task. *Behavior Research Methods*. DOI: 10.3758/s13428-022-01922-4. †Author list not verified.
15. <a name="cite_note-15">^</a> <sup>*[a](#cite_ref-15_0)*</sup> Daw, N. D., Gershman, S. J., Seymour, B., Dayan, P., & Dolan, R. J. (2011). Model-based influences on humans' choices and striatal prediction errors. *Neuron*, 69(6), 1204–1215.
16. <a name="cite_note-16" href="#cite_ref-16">^</a> Kool, W., Cushman, F. A., & Gershman, S. J. (2016). When does model-based control pay off? *PLoS Computational Biology*, 12, e1005090. †Author list not independently verified.
17. <a name="cite_note-17">^</a> <sup>*[a](#cite_ref-17_0)*</sup> Daw, N. D., O'Doherty, J. P., Dayan, P., Seymour, B., & Dolan, R. J. (2006). Cortical substrates for exploratory decisions in humans. *Nature*, 441(7095), 876–879.
18. <a name="cite_note-18">^</a> <sup>*[a](#cite_ref-18_0)* *[b](#cite_ref-18_1)*</sup> Chakroun, K., et al. (2020). Dopaminergic modulation of the exploration/exploitation trade-off in human decision-making. *eLife*, 9, e51260. †Author list not verified.
19. <a name="cite_note-19" href="#cite_ref-19">^</a> Ershadmanesh, S., Gholamzadeh, A., Desender, K., & Dayan, P. (2023). Meta-cognitive efficiency in learned value-based choice. *Conference on Cognitive Computational Neuroscience*, 29–32.
20. <a name="cite_note-20">^</a> <sup>*[a](#cite_ref-20_0)*</sup> Wilson, R. C., Geana, A., White, J. M., Ludvig, E. A., & Cohen, J. D. (2014). Humans use directed and random exploration to solve the explore–exploit dilemma. *Journal of Experimental Psychology: General*, 143(6), 2074–2081.
21. <a name="cite_note-21">^</a> <sup>*[a](#cite_ref-21_0)*</sup> Constantino, S. M., & Daw, N. D. (2015). Learning the opportunity cost of time in a patch-foraging task. *Cognitive, Affective, & Behavioral Neuroscience*, 15, 837–853. †End page not verified.
22. <a name="cite_note-22" href="#cite_ref-22">^</a> Charnov, E. L. (1976). Optimal foraging, the marginal value theorem. *Theoretical Population Biology*, 9, 129–136. †Pagination not verified.
23. <a name="cite_note-23" href="#cite_ref-23">^</a> Bustamante, L. A., et al. (2023). Effort Foraging Task reveals a positive correlation between individual differences in the cost of cognitive and physical effort in humans. *PNAS*, 120, e2221510120. †Author list not verified.
24. <a name="cite_note-24">^</a> <sup>*[a](#cite_ref-24_0)*</sup> Knutson, B., Westdorp, A., Kaiser, E., & Hommer, D. (2000). FMRI visualization of brain activity during a monetary incentive delay task. *NeuroImage*, 12, 20–27.
25. <a name="cite_note-25" href="#cite_ref-25">^</a> Knutson, B., & Peterson, R. (2005). Neurally reconstructing expected utility. *Games and Economic Behavior*, 52, 305–315. †Author list not verified.
26. <a name="cite_note-26" href="#cite_ref-26">^</a> Knutson, B., Adams, C. M., Fong, G. W., & Hommer, D. (2001). Anticipation of increasing monetary reward selectively recruits nucleus accumbens. *Journal of Neuroscience*, 21, RC159.
27. <a name="cite_note-27" href="#cite_ref-27">^</a> Oldham, S., et al. (2018). The anticipation and outcome phases of reward and loss processing: A neuroimaging meta-analysis of the monetary incentive delay task. *Human Brain Mapping*. DOI: 10.1002/hbm.24184. †Author list not verified.
28. <a name="cite_note-28">^</a> <sup>*[a](#cite_ref-28_0)*</sup> Treadway, M. T., Buckholtz, J. W., Schwartzman, A. N., Lambert, W. E., & Zald, D. H. (2009). Worth the 'EEfRT'? The Effort Expenditure for Rewards Task as an objective measure of motivation and anhedonia. *PLoS ONE*, 4, e6598.
29. <a name="cite_note-29" href="#cite_ref-29">^</a> Anderson, Z., Pokorny, V., Kenney, J., Gold, J. M., Waltz, J. A., Schiffman, J., et al. (2026). The effect of monetary versus point-based rewards on effort-cost decision making in individuals at clinical high risk for psychosis. *Schizophrenia Research*. DOI: 10.1016/j.schres.2026.07.009.
30. <a name="cite_note-30">^</a> <sup>*[a](#cite_ref-30_0)*</sup> Pizzagalli, D. A., Jahn, A. L., & O'Shea, J. P. (2005). Toward an objective characterization of an anhedonic phenotype: A signal-detection approach. *Biological Psychiatry*, 57, 319–327.
31. <a name="cite_note-31">^</a> <sup>*[a](#cite_ref-31_0)*</sup> Bechara, A., Damasio, A. R., Damasio, H., & Anderson, S. W. (1994). Insensitivity to future consequences following damage to human prefrontal cortex. *Cognition*, 50, 7–15.
32. <a name="cite_note-32" href="#cite_ref-32">^</a> Bowman, C. H., & Turnbull, O. H. (2003). Real versus facsimile reinforcers on the Iowa Gambling Task. *Brain and Cognition*, 53, 207–210. DOI: 10.1016/S0278-2626(03)00111-8. †Author list and pagination not verified.
33. <a name="cite_note-33" href="#cite_ref-33">^</a> Fernie, G., & Tunney, R. J. (2006). Some decks are better than others: The effect of reinforcer type and task instructions on learning in the Iowa Gambling Task. *Brain and Cognition*. †Pagination not verified.
34. <a name="cite_note-34" href="#cite_ref-34">^</a> Hedge, C., Powell, G., & Sumner, P. (2018). The reliability paradox: Why robust cognitive tasks do not produce reliable individual differences. *Behavior Research Methods*, 50, 1166–1186.
35. <a name="cite_note-35">^</a> <sup>*[a](#cite_ref-35_0)*</sup> Lejuez, C. W., et al. (2002). Evaluation of a behavioral measure of risk taking: The Balloon Analogue Risk Task (BART). *Journal of Experimental Psychology: Applied*, 8(2), 75–84. DOI: 10.1037//1076-898x.8.2.75.
36. <a name="cite_note-36">^</a> <sup>*[a](#cite_ref-36_0)*</sup> Rutledge, R. B., Skandali, N., Dayan, P., & Dolan, R. J. (2014). A computational and neural model of momentary subjective well-being. *PNAS*, 111(33), 12252–12257.
37. <a name="cite_note-37" href="#cite_ref-37">^</a> Blain, B., & Rutledge, R. B. (2020). Momentary subjective well-being depends on learning and not reward. *eLife*, 9, e57977.
38. <a name="cite_note-38">^</a> <sup>*[a](#cite_ref-38_0)*</sup> O'Doherty, J., Dayan, P., Schultz, J., Deichmann, R., Friston, K., & Dolan, R. J. (2004). Dissociable roles of ventral and dorsal striatum in instrumental conditioning. *Science*, 304, 452–454.
39. <a name="cite_note-39" href="#cite_ref-39">^</a> Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*, 275, 1593–1599.
40. <a name="cite_note-40">^</a> <sup>*[a](#cite_ref-40_0)*</sup> Seymour, B., O'Doherty, J. P., Dayan, P., Koltzenburg, M., Jones, A. K., Dolan, R. J., Friston, K. J., & Frackowiak, R. S. (2004). Temporal difference models describe higher-order learning in humans. *Nature*, 429, 664–667.
41. <a name="cite_note-41" href="#cite_ref-41">^</a> Seymour, B., O'Doherty, J. P., Koltzenburg, M., Wiech, K., Frackowiak, R., Friston, K., & Dolan, R. (2005). Opponent appetitive-aversive neural processes underlie predictive learning of pain relief. *Nature Neuroscience*, 8, 1234–1240. †Pagination not verified.
42. <a name="cite_note-42">^</a> <sup>*[a](#cite_ref-42_0)*</sup> Güth, W., Schmittberger, R., & Schwarze, B. (1982). An experimental analysis of ultimatum bargaining. *Journal of Economic Behavior & Organization*, 3(4), 367–388. DOI: 10.1016/0167-2681(82)90011-7.
43. <a name="cite_note-43" href="#cite_ref-43">^</a> Chen, Y., Liu, T. X., Shan, Y., & Zhong, S. (2023). The emergence of economic rationality of GPT. *PNAS*, 120(51), e2316205120.
44. <a name="cite_note-44">^</a> <sup>*[a](#cite_ref-44_0)*</sup> Berg, J., Dickhaut, J., & McCabe, K. (1995). Trust, reciprocity, and social history. *Games and Economic Behavior*, 10(1), 122–142. DOI: 10.1006/game.1995.1027.
45. <a name="cite_note-45">^</a> <sup>*[a](#cite_ref-45_0)*</sup> Heffner, J., Son, J.-Y., & FeldmanHall, O. (2021). Emotion prediction errors guide socially adaptive behaviour. *Nature Human Behaviour*, 5, 1391–1401. †Author list and pagination not verified.
46. <a name="cite_note-46">^</a> <sup>*[a](#cite_ref-46_0)*</sup> Hertwig, R., Barron, G., Weber, E. U., & Erev, I. (2004). Decisions from experience and the effect of rare events in risky choice. *Psychological Science*, 15, 534–539.
47. <a name="cite_note-47" href="#cite_ref-47">^</a> Fox, C. R., & Hadar, L. (2006). "Decisions from experience" = sampling error + prospect theory: Reconsidering Hertwig, Barron, Weber & Erev (2004). *Judgment and Decision Making*, 1, 159–161. †Pagination not verified.
48. <a name="cite_note-48" href="#cite_ref-48">^</a> Ruggeri, K., Panin, A., Vdovic, M., Većkalov, B., et al. (2022). The globalizability of temporal discounting. *Nature Human Behaviour*, 6(10), 1386–1397.
49. <a name="cite_note-49">^</a> <sup>*[a](#cite_ref-49_0)*</sup> Wolfe, J. B. (1936). Effectiveness of token rewards for chimpanzees. *Comparative Psychological Monographs*, 12, 1–72.
50. <a name="cite_note-50">^</a> <sup>*[a](#cite_ref-50_0)* *[b](#cite_ref-50_1)*</sup> Hackenberg, T. D. (2009). Token reinforcement: A review and analysis. *Journal of the Experimental Analysis of Behavior*, 91, 257–286. DOI: 10.1901/jeab.2009.91-257.
51. <a name="cite_note-51" href="#cite_ref-51">^</a> Cowles, J. T. (1937). Food-tokens as incentives for learning by chimpanzees. *Comparative Psychological Monographs*, 12, 1–96.
52. <a name="cite_note-52" href="#cite_ref-52">^</a> Agarwal, A., et al. (2018). Challenges of context and time in reinforcement learning: Introducing space fortress as a benchmark. arXiv:1809.02206. Preprint. †Author list not verified.
53. <a name="cite_note-53" href="#cite_ref-53">^</a> Kinley, I. (2023). A web-based implementation of the two-step human reinforcement learning task. Preprint. †Venue and year not verified.
54. <a name="cite_note-54" href="#cite_ref-54">^</a> Chen, D. L., Schonger, M., & Wickens, C. (2016). oTree — An open-source platform for laboratory, online and field experiments. *Journal of Behavioral and Experimental Finance*, 9, 88–97.
55. <a name="cite_note-55">^</a> <sup>*[a](#cite_ref-55)* *[b](#cite_ref-55_1)*</sup> Ahn, W.-Y., Haines, N., & Zhang, L. (2017). Revealing neurocomputational mechanisms of reinforcement learning and decision-making with the hBayesDM package. *Computational Psychiatry*, 1, 24–57. †Pagination not verified.
56. <a name="cite_note-56">^</a> <sup>*[a](#cite_ref-56_0)* *[b](#cite_ref-56_1)*</sup> Patch-foraging parameters as reported in *Nature Communications*, 14, 6122 (2023), doi:10.1038/s41467-023-41897-0, whose authors state the task was adapted in collaboration with Sara Constantino. †Author list and title not verified.
57. <a name="cite_note-57" href="#cite_ref-57">^</a> HAPNlab, *mid-task-deterministic*: "A variant of the fMRI Monetary Incentive Delay (MID) task in PsychoPy that uses fixed difficulty levels rather than a staircase that adapts target duration to a per-subject hit rate." Corroborated by trial protocols describing pre-scan titration to a ~66% success rate.
58. <a name="cite_note-58">^</a> <sup>*[a](#cite_ref-58_0)* *[b](#cite_ref-58_1)*</sup> LabNeuroCogDevel, *slipstask*: port of the Simplified Fabulous Fruit Game (de Wit, 2019 manual), documentation at https://labneurocogdevel.github.io/slipstask/. Block structures attributed there to Sjoerds et al. (2016) and de Wit et al. (2012).
