# Statistical Rethinking — reading notes

Richard McElreath, *Statistical Rethinking*, second edition (2020). References use the page numbers in the Kindle print replica.

## Chapter 1 — The Golem of Prague [pp. 1–18]

### Building a procedure [§1.1, pp. 1–4]

In the Prague legend, a clay figure can carry out an order beyond the strength of its maker. The trouble begins when the order and the maker's intention come apart. A model has a similar virtue. Following its rules faithfully can reveal an implication the researcher missed. The same fidelity can deliver an impressively precise answer to a poorly specified question.

- **Read Figure 1.1 as an index of procedures.** Its branches ask about measurements, group counts, and distributional assumptions. A researcher can follow them all the way to a test without having said what process produced the records. Two tables of fifty observations might represent fifty people or five people measured ten times. That difference matters to uncertainty even if both tables have identical columns.
- **Two design failures (p. 3).** A procedure is *inflexible* when the study needs an assumption the procedure gives us no way to express. It is *fragile* when its behavior under a broken assumption is difficult to anticipate. Building a model from components gives us somewhere to make a change and a way to inspect its consequences.
- A scientist also uses models to measure things that cannot be read directly from an instrument. Once a measurement is an estimate, an unexpected result raises questions about the measurement model as well as the physical process.

### What a failed prediction can tell us [§1.2, pp. 4–10]

**Three levels of a claim (pp. 5–7).** A hypothesis such as neutrality describes a family of possible histories. A process model chooses a population history, mutation process, and rules for changes in variant frequency. A statistical model predicts a particular record obtained from that process. Choosing to summarize one sample by a histogram discards information about which variants changed and when.

**Read Figure 1.2 in both directions.** In McElreath's example, a neutral population at equilibrium produces a power-law pattern in variant frequencies. Change its population history and another neutral process can produce a different pattern. Now keep the original pattern and change the mechanism. One model with fluctuating selection also yields a power law. This leaves two distinct problems for a test of the equilibrium model.

| Observation | What the comparison warrants | What remains possible |
|---|---|---|
| Frequencies agree with the power law | The equilibrium model survives this check | Fluctuating selection also predicts this feature |
| Frequencies depart from the power law | The equilibrium model or the observation assumptions need attention | Other neutral population histories remain candidates |

The constructive step on p. 7 is to follow the *same variants through time*. Compare predicted changes in their frequencies. Models that agree on a cross-sectional histogram may disagree about trajectories. A related point in the entropy sidebar is that a familiar distribution can arise from many processes. Recognizing a distribution can help fit a model while leaving the scientific explanation open.

**Measurement and falsification (pp. 7–10).** Modus tollens applies if a hypothesis entails a particular observation and that observation fails. Both premises deserve inspection. A verified sighting of a living ivory-billed woodpecker would settle a strict extinction claim, but identifying the bird from the available record was itself disputed. In the neutrino case, a loose connection in the timing apparatus offered a specific explanation for the apparent excess speed. Independent timing evidence from supernova neutrinos also bore on the interpretation. Each example asks which link in the argument the anomaly challenges.

A different issue arises even with flawless observation. A single black swan contradicts the claim of universal whiteness. A model allowing black swans with some positive frequency can generate one readily enough. The inferential task becomes estimating that frequency or comparing predictions under several frequencies. McElreath's discussion of scientific consensus concerns how people adjudicate such evidence, including auxiliary assumptions, measurement disputes and replication. A textbook retelling can hide the work needed to establish even one counterexample.

### Four modeling tools [§1.3, pp. 10–17]

- **Bayesian updating (pp. 10–13).** Imagine two candidate shapes for Saturn and a lens that blurs either image. In McElreath's thought experiment the instrument reproducibly shows a blur. An observer can still be uncertain about the fixed shape. Write down how each shape could produce this image and update their relative plausibility. If both predict it equally well, their prior odds survive the observation. A sharper instrument can change this comparison. A sampling distribution answers a question about variation across hypothetical repetitions. A posterior can describe the shape conditional on the observed image and the optical assumptions.
- **Jaynes connection (p. 13).** McElreath explicitly places his interpretation in the Cox–Jaynes tradition. In Jaynes's notation, background information conditions both sides of an inference. Here it includes the map from a state of the world to an observation. See [Jaynes on the quantitative rules](../jaynes-decks/ch02-quantitative-rules.html) and [Jaynes on comparing hypotheses](../jaynes-decks/ch04-hypothesis-testing.html).
- **Predictive comparison (pp. 13–14).** Fitting a flexible model can reward its ability to reproduce sample-specific noise. Cross-validation estimates how well a fitted model predicts held-out observations. An information criterion approximates predictive performance from a fitted model under its own assumptions. The estimates can expose overfitting and point to influential observations. They are useful even if no candidate wins decisively. The Neanderthal sidebar gives another reason to propose alternatives. Shared genetic patterns could arise through interbreeding or ancestral population structure.
- **Multilevel modeling (pp. 14–16).** Give each group's parameter a distribution, and estimate features of that distribution from the groups together. Information then passes between groups while their effects can still differ. This helps with repeated observations, uneven sample sizes and questions about variation across groups. It also avoids collapsing all the raw observations to averages before their uncertainty has been represented. Tukey's election forecasts illustrate the practical idea. Early information from related districts can inform a prediction for a district with few returns.
- **Causal graphs (pp. 16–17).** Moving branches can be an excellent sign of wind. A person shaking a branch changes what one observes without generating the weather that ordinarily explains the observation. Predicting the result of an intervention requires a causal account. A directed acyclic graph records assumed causal directions and helps determine what to measure and adjust for. Arrows need a scientific justification. Conditioning on a variable affected by the exposure can remove part of the effect one set out to estimate.

### Worked study example — two visits to a pond

This is an original calculation for the deck. McElreath's allele-frequency example motivates the design question, and Jaynes supplies the odds form of the update.

Suppose a random pond has frogs with probability ψ, an occupied pond produces a detection on any one visit with probability d, and an empty pond produces none. Visits are independent conditional on occupancy and the model, and occupancy stays fixed across visits. Compare two fully specified models.

| Model | Occupancy ψ | Detection d if occupied | Detection on one visit | Detection on both visits | Detection then silence |
|---|---:|---:|---:|---:|---:|
| A | 0.25 | 0.80 | 0.20 | 0.160 | 0.040 |
| B | 0.80 | 0.25 | 0.20 | 0.050 | 0.150 |

- For one visit the chance of hearing a frog is ψd. Even a survey of thousands of independent ponds with one visit each has exactly the same likelihood under these two candidates. A narrow interval for the product need not tightly constrain its two factors.
- Two detections at the **same** pond have probability ψd². Occupancy enters once because both visits share one latent state. Two detections at **different**, independently sampled ponds have probability (ψd)², or 0.04 under either candidate. Which pond was revisited is part of the data.
- Equal prior odds become 3.2 to 1 in favor of A after two detections at the same pond. Its posterior probability among these two candidates is 16/21. Hearing a frog and then silence instead gives A a posterior probability of 4/19. Neither calculation addresses unmodeled explanations. Persistent observer differences, changing occupancy, or false positive calls would change the likelihoods.
- For validation, holding out a visit at a known pond and holding out an entire pond answer different forecasting questions. For partial pooling, one might share information about detection across observers while allowing observer-specific detection rates. The data collection design must still permit occupancy and detection to be distinguished.

### Where the book goes [§1.4, pp. 17–18]

Chapters 2–3 develop updating and simulation. Chapters 4–8 use regression to study predictors, causal assumptions, interactions and predictive performance. Chapters 9–12 develop sampling methods and generalized linear models. Chapters 13–16 extend the strategy to shared variation, observation problems and models built from scientific mechanisms. Chapter 17 revisits the purpose of modeling.

Chapter 2, *Small Worlds and Large Worlds*, begins on p. 19.
