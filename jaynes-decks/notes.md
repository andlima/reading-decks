# Jaynes, *Probability Theory: The Logic of Science* — reading notes

Chapter-by-chapter digest in our own words, written while reading; the source
for the decks. Print page numbers in brackets. Chapters 1 to 4 were digested
before this file existed (their decks are the record).

## Chapter 5 — Queer uses for probability theory [pp. 119–148]

Opening epigraph: James Bernoulli (1713, Part 4, ch. III), roughly that applying
these rules carelessly will lead one badly astray. Theme of the chapter: run
probability theory backwards (after I. J. Good, 1950) to measure our own
degrees of belief, and collect case histories, some useful, some of the theory
gone wrong in exactly the way Bernoulli warned.

### 5.1 Extrasensory perception [119–120]
- What prior for "Mr Smith has perfect ESP" (guesses every number we write,
  1 to 10)? Zero is too dogmatic: the robot could then never be moved.
- Intuition only resolves plausibilities near 0 db. Trick: imagine an
  experiment and ask how much evidence would bring you to *serious doubt*
  (not to belief, which overshoots). Each correct guess is worth 10 db.
  After 4 correct guesses still unconvinced, so prior below −40 db; Jaynes
  would start to take it seriously around 10 correct, so his prior is about
  −100 db. Argument could move him ±10, maybe ±30 db, not more.
- But even 1000 correct guesses would not convince him: Chapter 4's
  resurrection of dead hypotheses. A hypothesis at −100 db cannot rise,
  because alternatives B₁, B₂, … sit above it (say at −60 db) and the
  astonishing data resurrect *them* instead.

### 5.2 Mrs Stewart's telepathic powers [120–126]
- Disclaimer: Jaynes cannot vouch the experiment happened or the data are
  valid; only that it is reported (Soal and Bateman 1954; also Lindley 1957,
  Bernardo 1980, Boring 1955).
- Design gives p = 0.2 per card guess, independent trials. Null hypothesis
  H_p: pure chance. Binomial (3.86): r_est = np ± √(np(1−p)) (5.1);
  n = 37100 gives 7420 ± 77. Reported r = 9410, f = 0.2536: that is 25.8
  standard deviations out (5.2).
- P(D|H_p) = C(n,r) pʳ(1−p)ⁿ⁻ʳ (5.3); Stirling (Ch. 9) gives
  A exp{nH(f,p)} (5.4) with H(f,p) = f log(p/f) + (1−f) log[(1−p)/(1−f)]
  = −0.008452 (5.5), the entropy of (f, 1−f) relative to (p, 1−p);
  A = √(n / 2πr(n−r)) = 0.00476 (5.6). L_p = 3.15 × 10⁻¹³⁹ (5.7).
- Small alone means nothing: ask whether the data are also improbable on
  the alternative. Bernoulli class H_q (0 ≤ q ≤ 1); the best, H_f with
  q = f, has zero entropy and L_f = A = 0.00476 (5.8). Ratio
  L_p/L_f = exp{nH} = exp{−313.6} = 6.61 × 10⁻¹³⁷ (5.9): data support H_f
  enormously.
- 5.2.1 Digression: the normal approximation (5.10), compare (4.72), keeps
  only the first term of H's expansion about the peak; gives exp{−333.1},
  exaggerating by exp{19.5} = 2.94 × 10⁸ (5.11). Normal approximations
  cannot be trusted far in the tails (25.8 σ out: 8 orders of magnitude
  wrong). Same flaw in the chi-squared test: those who use it to claim
  marvels gain such factors; the entropy calculation is as easy and
  trustworthy (the two agree within a σ or two of the peak).
- 5.2.2 Back to Mrs Stewart: P(H_f|DX) = P_f L_f / (P_f L_f + P_p L_p)
  (5.12); for an ESP researcher with a non-tiny prior, the posterior starts
  with over 100 nines. Why do we still not believe? (5.9) and (5.12) are
  naive: only H_p and H_f considered. Probability theory reasons from the
  information *actually used*; common sense here uses more.
- Deception hypotheses H₁ … H_k, from innocent record-keeping errors through
  a prank (a little mirror), selective reporting, to fraud; it does not
  matter who is deceived or whether deliberately. Maybe 100 plausible ones,
  but one suffices. P(H_f|DX) = P_f L_f / (P_f L_f + P_p L_p + Σ P_i L_i)
  (5.13); needs P_p L_p + Σ P_i L_i ≪ P_f L_f (5.14). If the L_i are of the
  order of L_f and P_p L_p is negligible, this is Σ P_i ≪ P_f (5.15).
- Each deception hypothesis is, to Jaynes, more likely than H_f, so (5.15)
  can never hold. Not because P_f = 0 dogmatically, but because every
  alternative that explains the verifiable facts is more plausible.
- Consequence: sensational data *defeat their own purpose*. If prior for
  deception exceeds prior for ESP, the more improbable the data under "no
  ESP, no deception", the more we believe in deception. Advocates of any
  marvel must first eliminate deception in the reader's mind: push the total
  prior for deception below that of ESP.
- Laplace saw it: Essai Philosophique (1814, 1819), chapter on the
  probabilities of testimonies; recitals of miracles lower belief among the
  educated (error or falsehood becomes probable) while raising it among the
  uneducated. Today: astrologers, cultists, etc. Not a verdict on the
  miracle itself: educated opinion was wrong about meteorites until the
  fall at Laigle (1803) studied by Biot changed it, Laplace included.
- Jaynes a victim himself: Bretthorst's 1987 thesis / Bretthorst (1988),
  Bayesian frequency estimation for nonstationary sinusoids (NMR decay,
  oceanographic chirps). A 50% gain would have been believed; orders of
  magnitude were not (prior on "charlatans" beat prior on "method that
  good"). Cured by many worked analyses and free programs so doubters could
  check on their own data.
- Warning: analysis (5.13) still naive: it ignores correlations; after a
  persistent deviation in the first few hundred trials, common sense would
  suspect some unknown systematic cause and expect it to persist. That would
  change the numbers but not the conclusion; proper tools come later
  (Dirichlet priors, exchangeable sequences, autoregressive models).
- Why does the naive −100 db for ESP still stand? Good's device of imagined
  results may be applied to any *imagined* state of knowledge, here "only
  ESP or pure chance". Knowing other possibilities exist in reality does not
  change the belief about ESP itself. So the device is widely usable,
  especially when prior information seems too vague to give numbers.
- Exercise 5.1: use imaginary results to find your own belief in three of:
  Caesar historical, Achilles historical, Earth > 10⁶ years old, living
  dinosaurs, owls see in total darkness, astrology, seat belts harmful, high
  interest rates combat / cause inflation. Hint: imagine H₀ against a single
  alternative H₁ with data D where P(D|H₀) ≈ 1 and P(D|H₁) computable;
  always take as H₀ the one you are inclined *not* to believe.
- Soal: deception hypothesis also supported by outside evidence (Hansel 1980;
  Kurtz 1985). Lasting lesson, nothing to do with ESP: a person may tell the
  truth and not be believed while the disbelievers reason rationally and
  consistently; probability theory as logic reproduces this automatically.
  Conjecture that it extends to other puzzling psychological phenomena.

### 5.3 Converging and diverging views [126–132]
- Mr A and Mr B differ on a controversial S because of different prior
  information I_A, I_B. Give both the same data D₁ … D_n: one expects
  convergence (Howson and Urbach 1989, p. 290 claim to prove it).
- A believer, B doubter: P(S|I_A) ≈ 1, P(S|I_B) ≈ 0 (5.16); Bayes for each
  (5.17). If D supports S, A barely moves (5.18) and B rises (5.19), so one
  conjectures |P(S|DI_A) − P(S|DI_B)| < |P(S|I_A) − P(S|I_B)| (5.20).
  True in special cases, false in general; nor does any other closeness
  measure, e.g. the log ratio, converge as a theorem. Convergence is not a
  general phenomenon.
- Observed: children converge; adults sometimes. Science converges on
  explanations; public controversy polarizes into extreme camps (Dreyfus
  affair, 20 years, Bredin 1986; nuclear power, abortion, criminal justice).
  Psychological experiments show divergence too; Kahneman and Tversky (1972)
  took that as an argument against Bayesian methods.
- Key from the ESP case: the new information is never S itself ("adequate
  precautions were taken and the performance happened", (5.21)) but that
  someone *claimed* S. If prior for S is below prior for being deceived, the
  claim pushes belief the other way. Same in science (a colleague claims a
  result) and news (a reporter claims an event).
- Scientists agree fast because the prior for deception among colleagues is
  low (hundreds of experiments a month, maybe one a decade later found
  wrong): we believe them like trusting children. In politics everyone is
  seen as motivated by interest or ideology, so the prior for deception is
  always high. Is that alone enough to block agreement?
- Log form of Bayes for a fixed S under two priors (5.22): log posterior
  ratio = log prior ratio + log likelihood term; mnemonic "log posterior =
  log prior + log likelihood" (5.23). Unlike Chapter 4's log-odds, the
  P(D|I) factors do not cancel (same hypothesis, different priors).
  With A the believer (log prior > 0): monotonic convergence if
  −log prior < log likelihood < 0 (5.24); monotonic divergence if
  log likelihood > 0 (5.25); convergence with reversal if
  −2 log prior < log likelihood < −log prior (5.26); divergence with
  reversal if log likelihood < −2 log prior (5.27). One datum can do
  anything.
- Scenario: D = "Mr N went on TV claiming a common drug is unsafe". Viewers
  A, B, C with priors P(S|I) for "safe" = (0.9, 0.1, 0.9). All agree that if
  unsafe N would say so: P(D|¬S I) = (1, 1, 1). But P(D|S I), N claiming it
  unsafe even though safe, = (0.01, 0.3, 0.99): A trusts N, C thinks him a
  rascal, B thinks him erratic. Posteriors for safe (0.083, 0.032, 0.899).
  In words: A lowers belief in safety by 20.0 db and stops buying; B, already
  against, strengthens by only 5.3 db; C moves 0.005 db and keeps using it.
  A and B converge (both trust N somewhat); A and C diverge because their
  priors for deception differ wildly.
- Not the only cause: X and Y agree on N, P(D|S I) = a, P(D|¬S I) = b
  (5.28), a < b means N more likely truthful, but priors x, y differ (5.29).
  Posteriors ax/(ax + b(1−x)) and ay/(ay + b(1−y)) (5.30): on the evidence
  (log-odds) scale both move by exactly log(a/b) (5.31), like the widget test
  of Chapter 4; on the probability scale they may converge or diverge
  (Exercise 5.2: exact conditions for (5.32)). a = b: N worthless, no change.
  a > b: distrust drives both opposite to N's intent; b → 0, certain he
  lies, both go to certainty of safety whatever the priors. Exercise 5.3:
  X and Y can never reverse; reversal needs a_x ≠ a_y and/or b_x ≠ b_y; is
  it possible? find sufficient conditions or prove impossible.
- Where (5.20) went wrong: a subtle mind projection fallacy, treating "D
  supports S" as an absolute property of D and S. Whether D supports S
  depends on prior information; the same D can support S for one and refute
  it for another. Another example in §5.7.
- So Kahneman and Tversky's "we are not Bayesians" looks different: people
  may use a more sophisticated Bayesian inference than the tests assumed.
- Deductive analogue: Wason and Johnson-Laird (1972), subjects testing "A
  implies B" treat it as "B implies A" rather than "not-B implies not-A";
  even logicians. Yet this leans Bayesian: if P(B|AX) > P(B|X) then
  P(A|BX) > P(A|X) (B supports A), and also P(¬A|¬BX) > P(¬A|X); as
  P(B|AX) → 1, Bayes gives P(¬A|¬BX) → 1 (the syllogism), not P(A|BX) → 1.
- Staged tests may only show subjects had different goals (thought the
  tests silly, or wanted to please); with real stakes (avoiding injury) they
  might reason better. Natural selection gives stronger grounds to expect
  basically Bayesian reasoning.

### 5.4 Visual perception – evolution into Bayesianity? [132–133]
- Adelbert Ames Jr (Dartmouth, physiological optics): illusions that make
  one misjudge size, shape, distance; Whitehead and Einstein saw their
  importance; Hadley Cantril (Princeton) filmed them (Cantril 1950).
- In infancy the brain builds assumptions from experience (near objects
  larger, more parallax, occlude far ones; straight lines look straight from
  any angle); kept because they correlate many experiences, as in
  perspective and 3D graphics. Only a situation where they fail changes them:
  in the Ames room a child crossing the room doubles in height.
- Conclusion: seeing is inference from incomplete information, of the same
  kind as this book's; failures are not in lens, retina or nerve but in the
  brain's inference when new data clash with prior information, which is
  exactly when an alternative hypothesis gets resurrected, and that is what
  we "see". Expect a close correspondence with Bayesian inference.
- Neural mechanism still unknown; Bayesian principles as a candidate
  organizing principle. Natural selection should favour it: reasoning that
  conflicts with Bayes is a survival disadvantage. Jaynes (1957b): given
  Cox's theorems, denying we reason in a Bayesian way is asserting we reason
  inconsistently on purpose.

### 5.5 The discovery of Neptune [133–140]
- Philosophers' question: how a scientist accepts or rejects theories. Two
  syllogisms (5.33): strong (A ⇒ B, B false, so A false) and weak (A ⇒ B, B
  true, so A more plausible), i.e. Bayes in the forms (5.34):
  P(A|¬BX) = P(A|X) P(¬B|AX)/P(¬B|X) and P(A|BX) = P(A|X) P(B|AX)/P(B|X).
  Does the second give a satisfactory quantitative weak syllogism as
  scientists use it? Example from Pólya (1954, vol. II, pp. 130–132).
- Uranus found by William Herschel 1781; within decades (a third of an
  orbit) it strayed from the Newtonian path. Naive strong syllogism: Newton
  refuted. But "Newton is false" was already at perhaps −50 db, so for
  Leverrier (1811–1877) and Adams (1819–1892, St John's, Cambridge) an
  alternative at perhaps −20 db was resurrected: there must be still
  another planet beyond Uranus pulling it.
- Working independently and backwards, Leverrier and Adams computed its mass
  and orbit with nearly the same result. Berlin received Leverrier's
  prediction 23 September 1846; Johann Gottfried Galle found Neptune that
  evening within about a degree of it (Smart 1947; Grosser 1979).
- How much did this raise Newton's theory? Pólya's notation: T = Newton's
  theory, N = the verified part of the prediction. P(T|NX) =
  P(T|X) P(N|TX)/P(N|X) (5.35), with P(N|X) = P(N|TX)P(T|X) +
  P(N|¬T X)P(¬T|X) (5.36). P(N|¬T X) is undefined until we say *which*
  alternative replaces Newton. If the only alternative forbade planets
  beyond Uranus, P(N|¬T X) = 0 and P(T|NX) = 1 whatever the prior; if the
  only alternative were Einstein's (same prediction here), P(T|NX) = P(T|X).
  Everything depends on: against which specific alternatives is Newton being
  tested? Scientists know this intuitively (the "Zilch experiment supported
  Wilson's theory until Woffson's curve went right through the points"
  anecdote).
- 5.5.1 Digression on alternative hypotheses: statisticians' ad hoc tests
  (chi-squared, etc.) refer to no alternative; Jeffreys (1939): no use
  rejecting H₀ unless in favour of a definite H₁ that fits better. Not about
  directly observable facts (x < y can be measured); about theories, of
  which only consequences are observed. Bayes says: unless the facts are
  impossible on H₀, it is meaningless to ask how much they confirm or refute
  H₀ "in themselves"; probability theory ranks H₀ only relative to the
  alternatives specified and cannot invent new ones. Mere improbability,
  however great, is no reason to doubt H₀ (essential for significance tests
  later).
- Arbuthnot (1710): 82 years of more boys than girls; on H₀ (p = 1/2) chance
  2⁻⁸² = 10⁻²⁴·⁷ (−247 db); saw "Divine Providence"; first rejection of a
  statistical hypothesis because the data are improbable. Criticisms: (1)
  Providence makes no definite predictions, so P(D|H₁) cannot be assigned
  (nor can it for the bare denial ¬H₀); and exactly equal numbers would
  look more supernatural. (2) On H₀ any specific sequence is that
  improbable: by his reasoning H₀ is rejected whatever the data. Without
  P(D|H₁) and the priors there is no well-posed problem. (3) H₀ hid an
  assumption of independence between years; an exchangeable H_ex allowing
  positive correlation could give the data far more than 2⁻⁸². Real tests
  needed Laplace, ~100 years later.
- Daniel Bernoulli, French Academy prize 1734: polar points of the planetary
  orbits on the unit sphere are too clustered for chance. Alternative not
  stated, but clearly implied: H₀ "chance" (spread over the sphere) vs H₁
  "attraction" (tend to coincide); evidence favours H₁. Laplace (1812): the
  comets' poles are scattered, so comets are not regular members of the
  solar system: two well-defined hypotheses, correctly compared.
- Even qualitatively, probability theory is normative: it shows that
  alternatives are needed before any rational test. Any acceptable
  significance test has implied alternatives; a statistician's formal test
  is always H₀ against a specified *class* of alternatives, a
  generalization of the multiple-hypothesis tests of Ch. 4 (4.31)–(4.49);
  orthodox treatments of composite hypotheses by ad hockeries never saw this.
- 5.5.2 Back to Newton: Pólya (1954, II, p. 131) implicitly took one
  alternative H₁: one more planet beyond Uranus, every direction on the sky
  equally likely. A cone of 1° covers π/(57.3)² ≈ 10⁻³ sr, so
  P(N|H₁X) ≈ 10⁻³/4π = 1/13000.
- Pólya's slip: he did not distinguish P(N|X) from P(N|¬T X), computing
  P(N|TX)/P(N|¬T X) = P(N|TX)/P(N|H₁X) (5.37). By Ch. 4 that is the ratio
  of posterior to prior *odds*: O(T|NX)/O(T|X) = 13000 (5.38). So whatever
  the prior, with H₁ the only alternative, the evidence for Newton rose by
  10 log₁₀ 13000 = 41 db. With H₂ (new planet in the ecliptic, longitude
  uniform, as Bernoulli and Laplace suggest): 10 log₁₀ 180 = 23 db. The
  problem is ill-defined, so anything between is reasonable.
- Pólya's worry: if the *probability* rose 13000-fold, the prior must have
  been below 1/13000, absurd for Newton; he took this as an inconsistency
  in Bayes' theorem and a danger in numerical use. Reading it as odds
  removes the objection: a typical example of objections to Bayes–Laplace
  vanishing on closer look. Reminiscence: at Jaynes's 1956 Stanford
  lectures Pólya sat in the front row and would turn round to answer
  audience questions correctly before Jaynes could (Pólya died at 97 in
  September 1985).
- Moral: the scientist's real situation is too complex for useful
  quantitative Bayes on rival theories, and there is no need: common sense
  handles the reasoning; the real difficulty is formulating new alternatives
  that fit better, after which evidence is usually overwhelming.
- Exercise 5.4: sequel. Neptune also seemed to stray; Percival Lowell
  predicted another planet; Clyde Tombaugh found Pluto, though not so close.
  Later, Pluto's moon showed its mass too small to cause the perturbation
  (via Brad Schaefer), so discrepancies unexplained; later still the mass
  estimates were found wrong and the discrepancies unreal. Where does
  Newton stand at each step? Update sequentially, or restart when a datum
  is found false? (Hoyt 1980; Whyte 1980.)
- No formal theory of "optimal hypothesis formulation": it rests on the
  creative imagination of Newton, Mendel, Einstein, Wegener, Crick (1988).
  Bayes used this way is legitimate in principle, of little use in practice;
  how scientists really judge theories is not well analysed (more in §5.9).

### 5.6 Horse racing and weather forecasting [140–143]
- Two recurring features: (a) information is often not the proposition S
  itself but a claim of S from a noisy, imperfect source; (b) a long line of
  writers misapply Bayes and then blame the theorem. Both in Richard C.
  Jeffrey (1983), the Princeton philosopher, "RCJ" (not Sir Harold
  Jeffreys).
- RCJ: P(A|BI) = P(A|I)P(B|AI)/P(B|I) (5.39); but new information is often
  uncertain, B with probability q, so Bayes "needs generalizing" to
  P(A)_J = q P(A|BI) + (1−q) P(A|¬BI) (5.40). Reply: if you don't accept B
  as true, why use it in Bayes that way? (5.40) is an ad hockery; it follows
  from the rules only if q is the *prior* P(B|I), which RCJ excludes (and
  then nothing is updated).
- Since it conflicts with the rules, it violates a desideratum: (1.39b),
  take all the information into account. Many different things could each
  give B probability q yet mean different things for A; (5.40) keeps only
  the part relevant through B.
- Fix without leaving Bayes: if B is uncertain, B was not the new
  information; it was some C with P(B|CI) = q. Condition on C:
  P(A|CI) = P(A|I)P(C|AI)/P(C|I) (5.41); expanding,
  P(A|CI) = P(A|BCI)P(B|CI) + P(A|¬BCI)P(¬B|CI) (5.42), i.e. with
  q ≡ P(B|CI), P(A|CI) = q P(A|BCI) + (1−q) P(A|¬BCI) (5.43). Like (5.40)
  only if P(A|BCI), P(A|¬BCI) do not depend on C: logic flow C → B → A
  (5.44) rather than C → A (5.45). C relevant to A only through B.
- RCJ shows such flows occur but misses that his rule then *is* the Bayesian
  result; otherwise it drops the information in C that bears on A
  directly, whether or not B. Image: at night sunlight reaches us only by
  reflection from the moon (RCJ's case); by day it comes straight from the
  sun whether or not the moon is up (what RCJ misses). Later (maximum
  entropy, generalized scattering) this becomes almost exact
  correspondence with Huygens' principle.
- Exercise 5.5: does the difference vanish as q → 1, i.e.
  P(A|BI) → P(A|CI)? If so, how small must 1−q be; if not, a scenario.
- RCJ's own scenario: A = my horse wins tomorrow; B = the track will be
  muddy; I = all I know about horse, jockey, races, life. The update comes
  from C = the TV forecaster showed today's map, quoted data and somehow
  announced probability q′ of rain. Taking C seriously drags in forecasting
  practice, the data, reliability, how the announced q′ relates to what the
  forecaster believes (his interests), and other routes C → A: jockey
  dazzled by sun, rival horse poor on cloudy days, wet track or not. So the
  full answer is vastly more complicated than (5.40), as it should be: the
  update for A depends on far more than q.
- 5.6.1 Discussion: everyday problems can be harder than scientific ones
  (many uncontrolled factors); full Bayes correct in principle, impossible
  in practice, "the cost of the computation is far more than we could hope
  to win on the horse". Approximations then, but Bayes stays the normative
  principle: what to aim for and the criterion of success.
- Generations failed to see Bayes is a *valid theorem* from elementary
  desiderata, and kept replacing it with intuitive ad hockeries, which prove
  satisfactory only where they agree with Bayes. Jaynes: 40 years, thousands
  of problems, never an unsatisfactory result (sometimes surprising at
  first, which is where Bayes is most valuable). Whenever Bayes and ad hoc
  methods disagree, the ad hockery's defect is easy to exhibit (as Ch. 2
  predicts). Squaring the circle: wasted effort until Lindemann (π
  transcendental) was known and understood; likewise careers wasted for want
  of Cox's theorems a century ago (answer to "they only confirm Bernoulli
  and Laplace"). Five decades of experience: the *failure* to follow the
  rules strictly causes the errors, paradoxes and controversies.

### 5.7 Paradoxes of intuition [143–144]
- Hempel's paradox: premise "an instance of a hypothesis supports it"; "all
  crows are black" ≡ "all non-black things are non-crows", so a white shoe
  supports it. The premise is not generally true, and judging support
  without alternatives hides that.
- Good (1967), "The white shoe is a red herring": World 1, 10⁶ birds, 100
  crows, all black; World 2, 2 × 10⁶ birds, 200000 black crows and 1800000
  white crows. One bird observed, a black crow: evidence
  10 log₁₀[(200000/2000000)/(100/1000000)] = 30 db (5.46), odds 1000:1 for
  World 2, i.e. *against* "all crows are black". Support depends on the
  alternatives and the prior information (same lesson as (5.20)). Hempel
  (1967) rejected it as unfair use of background information.
- ~100 such "paradoxes" come from faulty intuition, not faulty mathematics:
  someone asserts an intuitive principle, and when the analysis exposes it,
  rejects the analysis (marginalization paradox, Ch. 15). A colleague's
  quip: philosophers are free to do whatever they please because they need
  not get anything right; a responsible scientist does not urge a general
  principle on intuition alone. Harmful examples: Chapters 15 and 17.

### 5.8 Bayesian jurisprudence [144–146]
- Murder in New York City, 10⁷ people: e(guilty|X) = −70 db for any given
  person. Threshold to convict perhaps +40 db (roughly one wrong conviction
  in 10000; a judge holding juries to it might never err in a career).
  Higher protects the innocent but frees the guilty; Jaynes argues freeing
  1000 guilty men (200–300 reoffend at once, 100 more encouraged) harms
  society more than one false conviction. So about 110 db of evidence is
  needed.
- Motive: e(guilty|motive) = e(guilty|X) + 10 log₁₀[P(motive|guilty) /
  P(motive|not guilty)] ≈ −70 − 10 log₁₀ P(motive|not guilty) (5.47), as
  P(motive|guilty) ≈ 1. Significance depends on how many innocents also had
  a motive: a victim loved by all versus an unsavoury one. Juries would need
  telling.
- Enlightened judge counts N_m people with a motive: P(motive|not guilty) =
  (N_m − 1)/(population − 1) ≈ 10⁻⁷(N_m − 1) (5.48), so e(guilty|motive) ≈
  −10 log₁₀(N_m − 1) (5.49). The city's size cancels; still right for
  N_m = 1 or 2. Seen near the scene: depends on how many innocents were near.
  Bayes tells infallibly what is relevant. Literature: Vignaux and Robertson
  (1996). Even without numbers Bayes reproduces common sense qualitatively,
  Pólya's exhaustive demonstration which convinced Jaynes it is more than
  qualitative.
- Footnote 5: probability as logic fits issues of fact (did the defendant do
  it); a malpractice "reasonable judgment" question is a value judgment, not
  partial truth (Chs 13, 18).

### 5.9 Comments [146–148]
- Charles Misner: full confidence in a theory only once its limits of
  validity are known; relativity bounded Newton and confirmed it within
  v ≪ c; the first law of thermodynamics did the same for caloric theory
  (heat flow, no work). Attractive, but nobody's confidence rises by the
  theory being "overthrown"; and momentum conservation is used with full
  confidence precisely because no limits are known, yet it is not a
  tautology. Riddle unsolved.
- Relativity may not show all Newton's limits: maybe high accelerations too.
  F = ma and E = mc² combine to F = (E/c²)a (5.50): why should the force on a
  bundle of energy depend on c? If particles are extended structures, c
  sets how fast their parts learn of a force (exercise: derive (5.50);
  hint: force proportional to deformation before all parts move). Predicts
  a transient after a sudden force: F = ma only as steady state after light
  crosses the structure; testable perhaps.
- Confidence in Newton depends on the whole theoretical outlook. Practice is
  guided by unanalysed instincts; logic plus sociology (perhaps soteriology)
  of science; unclear whether skeptical conservatism toward new ideas
  stabilizes or obstructs.
- 5.9.1 What is queer? "Queer" = off the beaten track; every new
  application passes through it. Jurisprudence and serious psychological
  tests may become respectable; better problem formulation will make Bayes
  indispensable there. Next chapters: applications already respectable.
- Footnotes: (1) networks faking videotapes of news; (2) "implies" in logic
  vs ordinary language may confuse Wason subjects; (3) a full-size Ames room
  at the Exploratorium, San Francisco; (4) Cournot (1843) attacked Laplace and
  reinstated Arbuthnot's errors, a setback of a lifetime; (5) see §5.8.

Chapter 6, Elementary parameter estimation, begins on p. 149.

## Chapter 6 — Elementary parameter estimation [pp. 149–197]

Epigraph: R. A. Fisher (1956), calling the split between "point" and
"interval" estimation a distinction without a difference. Probability theory
as logic agrees: one calculation gives both. The split between hypothesis
testing and estimation is not real either: with very many discrete
hypotheses H_t (1 ≤ t ≤ n), choosing a hypothesis and estimating the index t
are the same; treat the index as the quantity of interest and you are doing
parameter estimation. Discrete index first.

### 6.1 Inversion of the urn distributions [149–150]
- Chapter 3: N, R known, predict the sample (pre-data). Now invert (Bayes,
  Laplace): data D ≡ (n, r) known, contents (N, R) unknown. Mathematically
  almost trivial, conceptually full of surprises.
- Sampling distribution is the hypergeometric (3.22):
  p(D|NRI) = h(r|N R, n) = C(N,n)⁻¹ C(R,r) C(N−R, n−r) (6.1).

### 6.2 Both N and R unknown [150–152]
- Drawing n balls proves N ≥ n. Intuition says r and the order of drawing
  cannot tell us more about N; that intuition hides an assumption.
- Joint posterior p(NR|DI) = p(N|I) p(R|NI) p(D|NRI)/p(D|I) (6.2), with a
  double-sum normalizer (6.3); marginal for N (6.4), or Bayes directly
  p(N|DI) = p(N|I) p(D|NI)/p(D|I) (6.5).
- Converting verbal prior information into p(NR|I) is open-ended, but usually
  the prior is simple.
- Intuition: data only truncate impossible values, p(N|DI) = A p(N|I) for
  N ≥ n, 0 below (6.6). True if all we learn is Z ≡ N ≥ n (6.7–6.9):
  relative probabilities unchanged, renormalized. Laplace took it as a
  basic principle. But by (6.5) it holds only if p(D|NI) does not depend on
  N for N ≥ n, and fails with prior information linking N and R: if we knew
  R < 0.06N, then data (n, r) = (10, 6) prove N > 100.
- Condition for data to be uninformative about N except truncation:
  p(D|NI) = Σ_R p(D|NRI) p(R|NI) = f(n, r) for N ≥ n (6.10), i.e.
  Σ_R C(R,r) C(N−R,n−r) p(R|NI) = f(n,r) C(N,n) (6.11): a discrete integral
  equation the prior p(R|NI) must satisfy, the hidden assumption. Most
  reasonable priors satisfy it, so estimating N is dull; focus on
  p(R|NDI) = p(R|NI) p(D|NRI)/p(D|NI) (6.12–6.13). Different priors give
  very different results.

### 6.3 Uniform prior [152–154]
- I₀: uniform p(R|NI₀) = 1/(N+1), 0 ≤ R ≤ N (6.14). Posterior
  p(R|DNI₀) = S⁻¹ C(R,r) C(N−R,n−r) (6.15) with the summation formula
  S = Σ_R C(R,r) C(N−R,n−r) = C(N+1, n+1) (6.16), so
  p(R|DNI₀) = C(N+1,n+1)⁻¹ C(R,r) C(N−R,n−r) (6.17); not hypergeometric (the
  variable is R, not r). The prior satisfies (6.11) (6.18): data say nothing
  about N beyond N ≥ n.
- Common-sense checks: zero when R < r or R > N − n + r (deduction); n = N
  gives Kronecker δ(R, r); n = r = 0 returns the prior 1/(N+1); one red ball
  (n = r = 1) gives 2R/(N(N+1)) (6.19), proportional to R as the Bernoulli
  urn result R/N suggests, and its normalization inadvertently derives
  Σ R = N(N+1)/2 (6.20). Probability theory as logic is an exact system:
  exact results survive arbitrary extreme conditions.
- Most probable R: set p(R′) = p(R′ − 1): R′ = (N+1) r/n (6.21) (compare the
  sampling peak (3.26)); next integer below if not integral. Sample fraction
  ≈ urn fraction, as intuition says.
- Mean: ⟨R⟩ + 1 = (N+2)(r+1)/(n+2) (6.22–6.24); expected fraction of red
  left in the urn ⟨F⟩ = (⟨R⟩ − r)/(N − n) = (r+1)/(n+2) (6.25).

### 6.4 Predictive distributions [154–157]
- Predict instead of estimate: R_i ≡ red on the i-th draw. p(R_{n+1}|DNI₀) =
  Σ_R p(R_{n+1}|RDNI₀) p(R|DNI₀) (6.27–6.28) = (r+1)/(n+2) (6.29), the same
  as (6.25): a probability is not a frequency, but the predictive
  probability at one trial equals the expected frequency in a specified
  class of trials.
- (6.29) is Laplace's rule of succession: central to Bayesian history and to
  the controversies over induction (Ch. 18 resolves them). Laplace got it
  from a mixture of binomials (6.73); the urn derivation dates from 1799
  (Zabell 1989), rediscovered by C. D. Broad (1918), stressed by Wrinch and
  Jeffreys (1919), W. E. Johnson (1924, 1932), H. Jeffreys (1939). Surprise:
  it does not depend on N.
- Accuracy: from (6.30–6.31), with p = ⟨F⟩ = (r+1)/(n+2),
  var(R) = p(1−p)(N+2)(N−n)/(n+3) (6.32);
  (R)_est = r + (N−n)p ± √(p(1−p)(N+2)(N−n)/(n+3)) (6.33). Sampling all
  (n = N) gives r ± 0. Fraction left in the urn:
  (F)_est = p ± √(p(1−p)(N+2)/((n+3)(N−n))) (6.34), less accurate as more is
  drawn; N → ∞ gives p ± √(p(1−p)/(n+3)) (6.35), the binomial result.
- Poll check: 1600 voters, 41% for a candidate, "±3%" margin. Relative
  accuracy ±0.03 needs n + 3 = (1−p)/p · 1/(0.03)² = (0.59/0.41) × 1111 =
  1598.9 (6.36), n ≈ 1596: pollsters appear to use this theory.
- Uniform prior matches intuition; other priors surprise, then turn out
  right after meditation. Severer tests follow.

### 6.5 Truncated uniform priors [157–158]
- I₁: known 0 < R < N (at least one of each colour): p(R|NI₁) = 1/(N−1) for
  1 ≤ R ≤ N−1 (6.37); summation formulas lose the R = 0, R = N terms
  (6.38–6.41), which involve δ(r,0) and δ(r,n).
- Surprise: for 0 < r < n the posterior is unchanged, p(R|DNI₁) =
  p(R|DNI₀) (6.42). Any sampling-only theory would differ (the sample space
  changed). But the data already prove by deduction that R ≠ 0, N, so
  whether the prior says so too cannot matter (more in §6.9.1).
- If r = 0: S = C(N+1,n+1) − C(N,n) (6.43) and
  p(R|r=0, NI₁) = C(N, n+1)⁻¹ C(N−R, n), 1 ≤ R ≤ N−1 (6.44). Within the
  range the relative probabilities are still unchanged: the ratio to the I₀
  posterior is (N+1)/(N−n), independent of R (6.45). r = 0 is evidence for
  R = 0, its most probable value under I₀; I₁ excludes it and squeezes the
  mass into a smaller range. Different priors need not give different
  conclusions, and whether they do depends on which data we happen to get.
- Exercise 6.1: posterior for r = n under I₁, its mean ± s.d. versus I₀;
  describe in words the effect of knowing 3 ≤ R ≤ N.

### 6.6 A concave prior [158–160]
- Why (r+1)/(n+2) rather than r/n? Rule of succession as a weighted average
  (r+1)/(n+2) = [n(r/n) + 2(1/2)]/(n+2) (6.46): data weight n, prior mean 1/2
  weight 2. The uniform prior acts like two observations, (n, r) = (2, 1).
  Is there a still less informative "pre-prior" I₀₀ that the data (2, 1)
  would turn into the uniform? Run Bayes backwards (6.47) with h(r = 1|N, R,
  n = 2) = R(N−R)/(N(N−1)) (6.48): no pre-prior makes the posterior flat on
  0 ≤ R ≤ N (it would be infinite at R = 0, N), but the truncated version
  works since the data (2, 1) exclude the ends.
- Concave prior p(R|I₀₀) = A/(R(N−R)), 1 ≤ R ≤ N−1 (6.49), emphasizing
  extremes. For 1 ≤ r ≤ n−1: posterior ∝ C(R−1,r−1) C(N−R−1,n−r−1)/(r(n−r))
  (6.50); summation formula (6.51); normalized p(R|DNI₀₀) =
  C(N−1,n−1)⁻¹ C(R−1,r−1) C(N−R−1,n−r−1) (6.52); with n = 2, r = 1 it is
  exactly the truncated uniform 1/(N−1) (6.53).
- Exercise 6.2: show the integral equation holds; posterior mean fractions
  R/N and (R−r)/(N−n) both equal the observed f = r/n (the prior gets zero
  weight); (R)_est/N = f ± √(f(1−f)/(n+1) · (1 − n/N)) (6.54), simpler
  than (6.33). Exercise 6.3: r = 0 or r = n need separate treatment; one
  ball, not red, drops the estimated red fraction from 1/2 to about 1/log N
  (uniform prior: 1/3).
- The concave prior gives simpler results but near-instabilities growing
  with N; as N → ∞ it tends to an improper prior, which gives absurd answers
  to some questions, sensible ones when the data are informative enough to
  remove the singularity.

### 6.7 The binomial monkey prior [160–163]
- I₂: monkeys filled the urn, each ball independently red with probability
  g. Prior p(R|NI₂) = C(N,R) g^R (1−g)^(N−R) (6.55), prior estimate
  Ng ± √(Ng(1−g)) (6.56). p(D|NI) = C(n,r) g^r (1−g)^(n−r) (6.57),
  independent of N, so (6.11) holds (6.58). Also of interest: p(R|DI)
  regardless of N, and how much learning R would tell about N (6.59).
- Rearranging binomials (6.61–6.62) gives p(R|DNI₂) = C(N−n, R−r)
  g^(R−r) (1−g)^(N−R−n+r) (6.63): (R)_est = r + (N−n)g ± √(g(1−g)(N−n))
  (6.64); fraction left (R−r)_est/(N−n) = g ± √(g(1−g)/(N−n)) (6.65).
- Astonishing: in (6.33) p came from the data; here g comes entirely from
  the prior. (6.65) is the estimate we would have made with no data at all.
  The binomial prior nullifies the data: sampling tells nothing about the
  unsampled balls, even after 99% of the population. Survey samplers would
  hate it, but it is correct: if your prior really is binomial, sampling is
  futile unless you sample nearly everything. Uncertainties are smaller than
  (6.33–6.34) by √((n+3)/(N+2)); the intriguing part is that (6.34) depends
  on the data while (6.65) does not.
- Why: the prior is so "loose" that it cuts the logical link between members
  of the population, exactly what independent monkey tosses mean:
  P(R₁R₂|I) = P(R₁|I)P(R₂|I); that independence survives into the posterior.
  Exercise 6.4: the "law of conservation of logical independence": when is
  P(R₁R₂|DI) = P(R₁|DI)P(R₂|DI) retained?
- Deep question for Part 2: does the appearance of a binomial distribution
  already imply logical independence of the events? (Ch. 3 showed causal
  independence must be read as logical independence.)

### 6.8 Metamorphosis into continuous parameter estimation [163]
- When hypotheses are so dense that neighbours have nearly the same
  observable consequences, no single one can be sharply favoured; treat the
  index t as a continuous parameter θ and ask for an estimate and its
  accuracy. Convention: Greek letters for continuous parameters, Latin for
  discrete indices and data.
- And back again: "θ lies in a < θ < b" is a compound hypothesis (Ch. 4),
  so interval estimation is compound hypothesis testing. Chapter 4 already
  slid from discrete tests to estimation (4.67) to compound tests (4.74).
  Orthodox statistics treats estimation and testing as different, largely
  because it cannot handle compound hypotheses or prior information (Ch. 17).

### 6.9 Estimation with a binomial sampling distribution [163–167]
- Binary outcomes everywhere (coin, battery starting the car, boy or girl,
  cheque arriving, student passing): Bernoulli trials (James Bernoulli,
  1713). Order of results may be meaningless (ten coins at once), meaningful
  but irrelevant (one coin 100 times, judging honesty), or crucial (patient
  recoveries after a new medicine a month ago: an urn whose contents may
  have changed). Conditions say if order is meaningful/known; probability
  theory should say if it is relevant.
- x_i = 1 for success, 0 otherwise (6.66); I: parameter θ, each trial
  success with probability θ independently (logical independence; causal
  may or may not hold). p(D|θI) = ∏ p(x_i|θI) = θ^r (1−θ)^(n−r) (6.67).
  Posterior p(θ|DI) = A p(θ|I) θ^r (1−θ)^(n−r) (6.68).
- Uniform prior p(θ|I) = 1 on [0,1] (6.69); Eulerian integral
  A⁻¹ = r!(n−r)!/(n+1)! (6.70); p(θ|DI) = (n+1)!/(r!(n−r)!) θ^r (1−θ)^(n−r)
  (6.71), Bayes' original result (4.67). Moments ⟨θ^m⟩ =
  (r+1)…(r+m)/((n+2)…(n+m+1)) (6.72); predictive p = ⟨θ⟩ = (r+1)/(n+2)
  (6.73), Laplace's original derivation of the rule of succession;
  (θ)_est = p ± √(p(1−p)/(n+3)) (6.74). These are the N → ∞ limits of
  (6.29), (6.35), which do not depend on N anyway.
- The concave pre-prior becomes the improper dθ/(θ(1−θ)) (6.75), whose
  integrals can diverge. Correct procedure: limit of the ratio Num/Den of
  finite sums (6.76), well behaved in general. Haldane (1932) and Jeffreys
  (1939) advocated this prior "in the innocent days before the
  marginalization paradox"; usually integrals converged and the ratio of
  limits gave the right answer anyway.

#### 6.9.1 Digression on optional stopping [166–167]
- n was not in the conditioning because the data tell us n. But we might
  fix n in advance (p(D|nθI)), or stop after r successes (p(D|rθI)) or at a
  log-odds u = log[r/(n−r)]. Does the stopping rule matter for θ?
- Boolean AA = A: saying a truth twice adds nothing; probability theory as
  logic keeps this (same truth value, same probability), so redundant
  information is never counted twice. p(nr order|nθI) = p(r order|nθI)
  since p(n|nθI) = 1 (6.77): the likelihood is the same whether the prior
  information or the data tell us n; and p(θ|nDI) = p(θ|DI) (6.79). Same for
  r, n−r, u, or any part of the data also in the prior.
- Some statisticians (Armitage 1960) say the stopping rule does matter:
  parts of the sample space for false values of r stay relevant after r is
  known. That violates AA = A. Same for any function f(D): knowing it in
  advance changes the sample space, not rational inference. Inference must
  depend on the data observed, not on data sets that might have been
  observed (Ch. 8: spooky consequences, psychokinesis, real damage).
- True but unobserved data are another matter: a big problem for orthodox
  statistics (wrong sampling distributions), a minor detail for us; they are
  relevant and behave like nuisance parameters.

### 6.10 Compound estimation problems [167–168]
- More than one process, not all outcomes observable; infer parameters and
  the unobserved data. Scenarios: (A) disease incidence p, then death rate θ;
  deaths c_k are public record, incidence n_k is not. (B) N mosquitoes bred
  weekly, fraction p fly onto campus, fraction θ of those caught; counts c_k;
  infer n_k and N. (C) radioactive source (²²Na, positrons): rate p of
  particles through the counter, each counted with probability θ; counts c_k
  per second; infer the n_k and the source strength.
- Two binary games in succession, only the last observed: recover censored
  data. Prior information about the process (how one catches the disease)
  changes the answers drastically. Goals: best estimate and its accuracy
  (Fisher's point and interval). Language of the radioactive source.

### 6.11 A simple Bayesian estimate: quantitative prior information [168–177]
- Counter efficiency φ: if φ is known, each particle passing makes a count
  with probability φ *independently*: logical independence (knowing other
  counts says nothing more). Causal independence holds regardless of anyone's
  knowledge; if φ is unknown, counts stay causally independent but are no
  longer logically independent (each tells us about φ), like sampling with
  replacement in Ch. 3. Confusing the two causes serious errors.
- c counts from n particles: binomial b(c|n, φ) = C(n,c) φ^c (1−φ)^(n−c)
  (6.80). Bootstrap: φ is "given by our teacher" until we can justify how it
  is measured; likewise r, the probability per second that a given nucleus
  sends a particle through the counter (N nuclei, N huge, half-life long).
- p(n|N, r) = C(N,n) r^n (1−r)^(N−n) (6.81); with N → ∞, r → 0, Nr → s
  (6.82–6.83) this becomes the Poisson p(n|s) = e^(−s) s^n/n! (6.84); s is
  the experimenter's "source strength", expected particles per second.
- Counts given s: resolve c into alternatives n, p(c|φs) = Σ_n p(c|φn)
  p(n|s) (6.85), since knowing n makes s irrelevant. Diagram (Fig. 6.1):
  s → n → c, causal and logical influence in a chain; same logic as the
  horse race of Ch. 5. Result p(c|φs) = e^(−sφ)(sφ)^c/c! (6.86), Poisson
  with mean ⟨c⟩ = sφ (6.87): intuitive mean, but nobody would guess it
  stays Poisson.
- Practice: c known, n unknown (counter as monitor; n needed for a
  cross-section). Bayes p(n|φcs) = p(n|s) p(c|nφ)/p(c|φs) (6.88) =
  e^(−s(1−φ)) [s(1−φ)]^(n−c)/(n−c)! (6.89): Poisson in n − c with parameter
  s(1−φ), shifted up by c (n ≥ c). ⟨n⟩ = c + s(1−φ) (6.90).

#### 6.11.1 From posterior distribution function to estimate [172–177]
- Which single estimate and which accuracy to report is a decision problem
  ("what should we do?", value judgments; Chs 13, 14), beyond inference
  ("what do we know?"). Preliminary discussion.
- Laplace (1774): estimator α*(D, I), error e = α* − α; minimize expected
  |e|, his "most advantageous" method. Rejected for 150 years in favour of
  Gauss and Legendre's least squares (expected e²). Early works blurred
  whether the expectation was over the sampling pdf of α* (ignores prior
  information; bad consequences, Ch. 13) or over the posterior of α (what we
  want).
- ⟨(α − α*)²⟩ = (α* − ⟨α⟩)² + (⟨α²⟩ − ⟨α⟩²) (6.91): choose α* = ⟨α⟩
  (6.92), the posterior mean; the remainder is var(α) (6.93), the variance
  of the robot's distribution for α (not "of α"), which nothing can reduce.
  Holds for any posterior with finite first two moments; mean ± s.d. is
  the usual, easiest summary and, for sharp symmetric posteriors, not
  pragmatically different from others. Used silently in the urn problems.
- Against it: squared error makes an error twice as large four times as
  serious, so the mean chases large improbable errors and is sensitive to
  the tails: one very rich man in a poor village drags the average wealth.
  Not invariant: for λ = λ(α) (α³, log α), ⟨λ⟩ ≠ λ(⟨α⟩) in general (6.94);
  reparametrizing changes what "good" means.
- Laplace's criterion: minimize E = ⟨|α⁺ − α|⟩ (6.95); dE/dα⁺ = 0 gives
  P(α > α⁺|DI) = 1/2 (6.96): the posterior *median*. For monotonic λ(α),
  λ⁺ = λ(α⁺); every percentile is invariant (6.97–6.98). Median plus
  interquartile span mean the same in any parametrization, and exist even
  when ⟨α⟩, ⟨α²⟩ diverge.
- Median weighs an error twice as large only twice as seriously: more
  *robust* to the tails; untouched by any change that moves no probability
  across it (the rich man leaves the median wealth alone). Robustness is
  often held up against Bayes, but it can always be bought by throwing away
  cogent information, which nobody would want if aware of it (Ch. 20).
- Laplace's estimates have two real advantages, but were hard to compute by
  hand, so least squares won by expedience. Computers make quartiles
  (x₂₅, x₅₀, x₇₅) trivial; only habit keeps the moments.
- Posterior mode (peak) α̂: with a flat prior near the peak it equals the
  maximum likelihood estimate (MLE) α′, named by Fisher in the 1920s but
  used by Laplace and Gauss a century earlier as the "most probable value"
  (Ch. 16 on why Fisher could not call it that; Ch. 13 on merits). Here only
  pragmatic comparison.
- The orthodox visitor: MLE, "the most important general method of
  estimation so far known" (Cramér 1946, p. 498). Likelihood p(c|φn) in n
  peaks where n(1−φ)/(n−c) = 1 (6.99): (n)_MLE = c/φ (6.100).
- Numbers: φ = 0.1, s = 100 per second, so ⟨c⟩ = 10; this second c = 15.
  MLE (and first instinct): each count is ten particles, 150. The robot:
  ⟨n⟩ = 15 + 100(1 − 0.1) = 105 (6.101). In general ⟨n⟩ = s + (c − ⟨c⟩)
  (6.102): k extra counts are evidence for k extra particles, not 10k.
  Surprising to experimental physicists.
- Common sense: with ⟨c⟩ = 10, fluctuations of ±3 counts are expected even
  at a steady flux; flux fluctuations of ±√100 = ±10 particles mean only ±1
  count. A low-efficiency counter cannot measure flux fluctuations: they are
  mostly the counter's own. Disease version: if the disease is mild, yearly
  death counts do not track incidence, especially with a steady cause (a
  contaminated water supply); if nearly everyone infected dies at once,
  deaths track incidence whatever the cause.
- The difference is prior information in s: MLE maximizes p(c|n) alone
  (150); Bayes multiplies by p(n|s) first. Simple prior information can
  change conclusions greatly.
- Exercise 6.5: dead time Δt (two particles within Δt give one count);
  literature Bortkiewicz (1898, 1913), Takacs (1958).

### 6.12 Effects of qualitative prior information [177–178]
- Fig. 6.2, described: two robots, Mr A and Mr B, the source hidden in
  another room. (a) Mr A's problem: separate chains n_k → c_k for each
  second, logically independent of each other. (b) Mr B's: one node s
  feeding every n_k, which then feeds c_k, so knowing s exists makes n₂
  relevant to n₁.
- Mr A knows nothing about the source (maybe an accelerator switched on and
  off, or little men running sources to the window). Mr B knows one
  qualitative fact: a long-lived radioactive sample in a fixed position,
  strength unknown (but not infinite: the lab is not vaporized; Mr A is
  assured of that too). Both know φ = 0.1. First second: c₁ = 10. Mr A:
  p(n₁|φc₁I_A) = p(n₁|I_A) p(c₁|φn₁I_A)/p(c₁|φI_A) (6.103–6.104). What is
  p(n₁|I_A)? For a theory of "physical" probabilities, no basis at all.

### 6.13 Choice of a prior [178–179]
- No "objectively true" probability: the prior describes Mr A's own state
  of knowledge, on which he is the final authority (formal principles in
  Chs 11, 12). Only that n₁ is finite and no reason for structure
  (oscillations or jumps would claim information he lacks). Not unique, and
  need not be: Jeffreys (1939), almost any prior smooth over the region of
  high likelihood gives substantially the same conclusions.
- Uniform up to a large N (6.105), ad hoc stand-in for "the lab survives";
  N ~ 10⁶⁰ would vaporize the galaxy (about 10⁶⁰ atoms). If conclusions
  depended on N he would have to think harder; they do not.

### 6.14 On with the calculation! [179–181]
- 1/N cancels: p(n₁|φc₁I_A) = A p(c₁|φn₁) for n₁ < N (6.106–6.107).
  Likelihood peaks at c₁/φ = 100 and falls like n₁^c₁ e^(−n₁φ), so the sum
  converges fast; with N a few hundred it equals the infinite sum. So pass to
  N → ∞ *after* Bayes, not because N is infinite but because it changes
  nothing and simplifies. Summation formula Σ C(m+a, m) mⁿ xᵐ =
  (x d/dx)ⁿ (1−x)^(−(a+1)) (6.108); A⁻¹ ≈ 1/φ (6.109). Exercise 6.6: size
  of the missing terms S(N) (6.110): fractional discrepancy
  δ ≈ e^(−Nφ)(Nφ)^c₁/c₁! (6.111); with φ = 0.1, c₁ = 10, any prior detail
  beyond n₁ ≈ 270 changes conclusions by under 1 part in 10⁴ (beyond 340,
  10⁻⁶; beyond 400, 10⁻⁸).
- Typical of how prior range matters: a valid question of principle with
  pragmatic consequences usually strictly nil at finite decimal places, yet
  some claim a qualitative change between N = 10¹⁰ and N = ∞. If prior
  information encroached on n₁ < 270 it would matter, rightly, being cogent.
- Mr A's posterior p(n₁|φc₁I_A) = φ p(c₁|φn₁) = C(n₁, c₁) φ^(c₁+1)
  (1−φ)^(n₁−c₁) (6.112): mode = MLE = c₁/φ = 100 (6.113); mean via
  (6.114–6.115) ⟨n₁⟩_A = c₁ + (c₁+1)(1−φ)/φ = (c₁ + 1 − φ)/φ = 109 (6.116).
- Mr B: fixed source of unknown strength s < S₀, uniform prior for s:
  p(n₁|I_B) = (1/S₀)∫₀^S₀ s^n₁ e^(−s)/n₁! ds (6.117) ≈ 1/S₀, constant for
  n₁ well below S₀ (6.118). Unless S₀ is below ~300, his posterior and
  estimates are the same as Mr A's (6.119): his extra knowledge has not
  helped, yet.

### 6.15 The Jeffreys prior [181–183]
- Jeffreys (1939, ch. 3): complete ignorance of a positive continuous
  quantity is uniform in its logarithm, p(s|I_J) ∝ 1/s on 0 ≤ s < ∞ (6.120).
  Not normalizable but usable when integrals converge, or as the limit of
  proper priors; if even that leaves an improper posterior, the robot is
  warning that the data say too little about very large or very small s.
- Jeffreys's reason: invariance. Uniform in s differs from uniform in s² or
  s³, but 1/s says the same thing for every power s^m. Proper justification
  later (Ch. 12, transformation groups): consistency (equivalent states of
  knowledge, equivalent assignments) uniquely gives Jeffreys's rule for a
  scale parameter; marginalization theory derives it as the only prior for
  a scale parameter uninformative about other parameters. The open question
  is only whether s is a scale parameter here.
- Results: p(n₁|I_J) = 1/n₁, p(c₁|I_J) = 1/c₁, p(n₁|φc₁I_J) =
  (c₁/n₁) p(c₁|φn₁) (6.121); mode (c₁ − 1 + φ)/φ = 91, mean c₁/φ = 100
  (6.122): Jeffreys lowers both estimates by 9, bringing the mean back to
  the MLE.
- Moral: a drastic change of a non-peaked prior, with meagre data, moved the
  result under 10%, small next to the inevitable error. Rule of thumb
  (6.113, 6.116, 6.122): one more power of α in the prior ≈ one more data
  point. Likelihood relative width ~ 1/√n; one more power of α adds a slight
  slope near the peak, a fractional shift ~ 1/n against an inevitable error
  ~ 1/√n. Ten counts: uniform vs Jeffreys just under 10%; 100 counts: error
  ~10%, prior difference under 1%. Arguments over "complete ignorance"
  priors, like prior ranges, are pragmatically "quibbling over pretty small
  peanuts"; in principle they matter (Ch. 12). Jeffreys is theoretically
  right but a small-sample refinement; old debates ignored actual
  performance.

### 6.16 The point of it all [183–186]
- Next second: c₂ = 16. Mr A sees no link between intervals: n̂₂ = 160,
  ⟨n₂⟩ = (c₂ + 1 − φ)/φ = 169 (6.123–6.124); his n₁ estimate is unchanged.
- Mr B's qualitative fact now pays: p(n₁|φc₂c₁I_B) = p(n₁|φc₁I_B)
  p(c₂|φn₁I_B)/p(c₂|φc₁I_B) (6.125). Resolve c₂ through s (6.126), with
  p(s|φn₁I_B) = p(n₁|φs) for n₁ ≪ S₀ (6.127): p(c₂|φn₁I_B) =
  C(n₁+c₂, c₂) φ^c₂/(1+φ)^(n₁+c₂+1) (6.128). Result, not binomial:
  p(n₁|φc₂c₁I_B) = C(n₁+c₂, c₁+c₂) (2φ/(1+φ))^(c₁+c₂+1) ((1−φ)/(1+φ))^(n₁−c₁)
  (6.129). Same result by resolving over s directly (6.130): a severe
  consistency test passed.
- Mode: n̂₁ = c₁/φ + (c₂ − c₁)(1−φ)/(2φ) = (c₁+c₂)/(2φ) + (c₁−c₂)/2 = 127
  (6.131–6.132); mean ⟨n₁⟩_B = (c₁+c₂+1−φ)/(2φ) + (c₁−c₂)/2 = 131.5 (6.133);
  for n₂ by symmetry 133 and 137.5 (6.134). Both raised; mode–mean gap
  halved (narrower posterior).
- Why: knowing c₁ and c₂ improves his estimate of s, relevant to n₁. Mr A
  has one route c₁ → n₁; Mr B also has c₂ → n₂ → s → n₁. That route alone
  gives (6.135); his final distribution is the product of the two routes'
  distributions, up to normalization (6.136), because
  p(c₁c₂|φn₁) = p(c₁|φn₁)p(c₂|φn₁): the indirect route is a correction
  factor. More seconds c₃ … c_m should do better still, perhaps as well as
  knowing s exactly in the limit.

### 6.17 Interval estimation [186]
- Best: show whole posteriors and say "90% of the probability lies in
  α < n₁ < β"; here standard deviations. Tchebycheff: probability within
  ⟨n⟩ ± tσ is at least 1 − 1/t² (6.139): at least 3/4 within 2σ, 8/9
  within 3σ, for any distribution with finite ⟨n⟩, ⟨n²⟩.

### 6.18 Calculation of variance [186–188]
- var(n₁|φc₁I_A) = (c₁+1)(1−φ)/φ² (6.140); var(n₁|φc₂c₁I_B) =
  (c₁+c₂+1)(1−φ²)/(4φ²) (6.141); Jeffreys c₁(1−φ)/φ² (6.142).
- Table 6.1 (problem 1: c₁ = 10; problem 2: c₁ = 10, c₂ = 16), most probable
  and mean ± s.d.:
  A: n₁ 100, 109 ± 31 | n₁ 100, 109 ± 31 | n₂ 160, 169 ± 39.
  B: n₁ 100, 109 ± 31 | n₁ 127, 131.5 ± 25.9 | n₂ 133, 137.5 ± 25.9.
  Jeffreys: n₁ 91, 100 ± 30 | n₁ 121.5, 127 ± 25.4 | n₂ 127.5, 133 ± 25.4.
- Mr B changed estimates and reduced the probable error. Purely
  qualitative prior information, nothing to do with frequencies, can
  greatly alter conclusions from a data set; nearly every real problem has
  such information, so methods ignoring prior information can mislead
  dangerously, and working once guarantees nothing next time.
- Mr B with only c₂ (indirect route, 6.135): n̂₁ = c₂/φ = 160,
  (c₂+1)/φ ± √((c₂+1)(φ+1))/φ = 170 ± 43.3 (6.143–6.144): slightly worse
  than the direct route at equal counts ((1+φ) replaces (1−φ)); equal for
  low efficiency, direct route far better as φ → 1. As common sense says.

### 6.19 Generalization and asymptotic forms [188–190]
- With s known exactly, s.d. of (6.89) is √(s(1−φ)) = 10.8 for s = 130; Mr B
  is about 2.5 times that. With more intervals c₁ … c_m:
  p(n_k|φc₁…c_mI_B) = ∫ ds p(n_k|φsc_kI_B) p(s|φc₁…c_mI_B) (6.145) (given s,
  other c_i are irrelevant to n_k). Bayes: p(s|φc₁…c_mI_B) ∝ p(s|I_B)
  Π p(c_i|φsI_B) (6.146) → (mφ)^(c+1) s^c e^(−msφ)/c! (6.147), c = total
  counts. Mode c/(mφ), mean (c+1)/(mφ), var = ⟨s⟩/(mφ) (6.148): sharpens to
  δ(s − s′), s′ = lim c/(mφ) (6.149–6.150).
- How the limit is approached: expand log of (6.147) about ŝ to second
  order: Gaussian A exp{−c(s−ŝ)²/(2ŝ²)} (6.151), small *difference* from the
  exact form for all s (not small ratio); estimate ŝ(1 ± 1/√c) (6.152).
  Generally posteriors go Gaussian as data grow: any function with a single
  rounded maximum, raised to a high power, does (Ch. 7 on why).
- Then p(n_k|c₁…c_mI_B) (6.153–6.154) generalizes (6.135); as m, c → ∞
  with c/(mφ) → s′ it becomes the Poisson (6.155) = (6.89): Mr B's s.d.
  falls from 26 to 10.8, vs Mr A's 31. Finite m: ⟨n_k⟩ = c_k + ⟨s⟩(1−φ)
  (6.156; compare 6.90), n̂_k = c_k + ŝ(1−φ) (6.157).
- Mr B's revised estimates lie within Mr A's error bars; disconcerting if
  not, but no theorem guarantees it. If c₂ had jumped to 80, Mr B should
  doubt I_B: a "something else" hypothesis at −100 db resurrected, as in
  Ch. 4.
- Exercise 6.7: restate for a medical researcher judging public-health
  measures from death counts only, including when the model fits reality.

### 6.20 Rectangular sampling distribution [190–192]
- The taxicab problem (oral folklore, absent from orthodox literature): on a
  night train stopped at an unknown town you see a taxi numbered 27. How many
  taxis N? Intuition says 2 × 27 = 54, without a rationale. Model: taxis
  1 … N, the one seen equally likely any; deductively N ≥ 27; beyond that it
  depends on one's statistical indoctrination.
- Continuous version, possibly several taxis: data D = {x₁ … x_n}, each
  independently uniform on [0, α]; estimate the width α. Exercise: the
  discrete taxicab solution and its exact relation to the continuous one.
- p(x_i|αI) = 1/α on 0 ≤ x_i ≤ α (6.158); p(D|αI) = α^(−n) when all data lie
  in [0, α], else zero (6.159). Trivial-looking problems reveal deep things.
- Posterior p(α|DI) = p(α|I) p(D|αI)/p(D|I) (6.160). A proper prior and a
  bounded likelihood always give a proper posterior unless data contradict
  other information: a negative datum contradicts the model (the I that
  chose it), and the robot crashes (both vanish identically). Data can fit
  the model yet contradict the prior: with prior uniform on
  [α₀₀, α₁] (6.161), a datum above α₁. As anticipated in Chs 1–2: D and I
  are conjunctions of many propositions; a hidden contradiction anywhere
  leaves the empty set. Assume consistency; then the rules give the exact
  answer.
- p(D|I) = ∫_R (α₁ − α₀₀)^(−1) α^(−n) dα (6.162), R: α₀₀ ≤ α ≤ α₁ and
  x_max ≤ α ≤ α₁ (6.163). If x_max ≤ α₀₀ the data values are irrelevant
  (only n matters); if α₀₀ ≤ x_max the prior lower bound is superseded.
  Result for n > 1: p(α|DI) = (n−1)α^(−n)/(α₀^(1−n) − α₁^(1−n)) on
  α₀ ≤ α ≤ α₁, α₀ = max(α₀₀, x_max) (6.164).

### 6.21 Small samples [192–193]
- Orthodox small-n pathologies (Ch. 17: estimators outside the parameter
  space, deductively impossible) are passed over rather than taken as signs
  of error. Bayesian analysis has no pathological exceptions given no
  outright contradictions and proper priors.
- n = 1: (6.164) looks like 0/0, but a fresh derivation gives
  α^(−1)/log(α₁/α₀) (6.165). n = 0: no data, p(D|αI) = p(D|I) = 1, the
  posterior is the prior (6.166), as common sense demands.

### 6.22 Mathematical trickery [193–195]
- Both results are already inside (6.164): in the real problem n is a
  non-negative integer, but the expression is well defined for complex n
  and, with α₁ finite, an entire function of n. Mathematics may use any
  analytic property. Limit n → 1: (n−1)/(α₀^(1−n) − α₁^(1−n)) →
  1/log(α₁/α₀) (6.167) gives (6.165); n = 0 forces α₀ = α₀₀ and gives
  (6.166). Moments and percentiles are entire in n too: compute once for
  all n, taking limits at 0/0 or ∞/∞; this always agrees with redoing the
  calculation for that n.
- α₁ finite: all moments exist, ⟨α^m⟩ = (n−1)/(n−m−1) ·
  (α₀^(1+m−n) − α₁^(1+m−n))/(α₀^(1−n) − α₁^(1−n)) (6.168); limits at n = 1
  and m = n − 1 give the explicit forms (6.169). No singular results.
- Exercise 6.8: explicit estimates and accuracy vs common sense.
  Exercise 6.9: α₁ → ∞: some moments cease to exist; when do mean ± s.d.
  or median ± interquartile span survive, especially for small n?

### 6.23 Comments [195–197]
- (6.129) and (6.152) need prior and posterior probabilities and
  integrating out a nuisance parameter with respect to a prior: Mr B's
  results seem beyond orthodox methods. Probability as logic followed only
  the product and sum rules and gave sensible, useful results; sometimes
  merely qualitative prior information was essential.
- Not new: Bertrand (1889). St Malo: for a century more deaths at high
  tide than at low; Channel shipwrecks more frequent with a north-west
  wind. Same form of evidence, but we accept the wind and demand far more
  before the tide affects the Malouins' last hour: the prior probability of
  the cause matters. So against Fisher's "let the data speak for
  themselves": they cannot, and never have.
- MLE takes one factor only; without prior judgment it always favours the
  "sure thing" hypothesis H_S (every detail inevitable, p(D|H_S) = 1), the
  maximum-likelihood hypothesis over all hypotheses; only its tiny prior
  rejects it. Specifying a model is partial prior information (the
  parameter space) but gives no prior over it, e.g. that the parameter is
  almost surely in some finite domain.
- Jaynes as a student saw Fisherians treat any use of prior information as
  a breach of objectivity; Fisher could manage because his problems had
  little cogent prior information and plenty of data.
- Gould (1989), Burgess shale: two paleontologists read the same fossil
  *Aysheaia* oppositely; Gould calls it a controlled psychological
  experiment: same data, revised presupposition.
- Mechanism: data cannot say whether a hypothesis supplies a physical
  mechanism consistent with known physics; only prior information can. A
  fantasy of invisible elves generating the data has just as high a
  likelihood but no credence.
- Lovecraft called common sense a lack of imagination; rather, accumulated
  unchanging prior information about the world is what lets a mature person
  reject arbitrary fantasies.
- Whether evidence supports a causal effect is now a bitter policy question
  (courts, legislatures), yet orthodox "expert witnesses" have no place for
  cogent prior information. Bertrand saw it the year before Fisher was born.
  The chapter begins and ends with Fisher (Ch. 16).
- Footnotes worth keeping: (8) robustness is wanted only when unsure of the
  model; full Bayesian analysis over all candidate models gets it
  automatically (jackknife, redescending psi functions are first-order
  approximations). (10) MLE fails outright with a flat-topped likelihood
  (generalized inverse problems). (11) a prior changes conclusions much only
  by modulating the likelihood near its peak. (12) the 1/√n rule fails for
  locating a discontinuity and for strongly correlated data. (14)
  Tchebycheff proof (6.138), see Savage (1961). (15) sharp bounds are ideal
  limiting cases, like geometry's perfect triangles. (17) analytic
  continuation trick, from W. W. Hansen (differentiating with respect to π).
  (18) children invent sure-thing hypotheses for a milk puddle; (19)
  "correlation does not imply causation"; (20) Gardner (1957, 1981):
  suppressing inconvenient prior information is the charlatan's tool.
- Chapter 7 (p. 198), The central, Gaussian or normal distribution, opens
  with de Morgan (1838).

## Chapter 7 — The central, Gaussian or normal distribution [pp. 198–242]

Epigraph: Augustus de Morgan (1838), hoping that a simple explanation of the
"celebrated integral" would one day be found. Jaynes's opening: de Morgan was
puzzled that methods built on the Gaussian error law worked so well even when
the law was implausible as a frequency statement. Feller (after-dinner speech,
mid-1950s) denounced Gaussian probability distributions for errors because real
error frequencies are almost never Gaussian; Barnard (1983) still asked why we
have so long managed with normality assumptions. Jaynes claims to explain both
the ubiquitous use and the ubiquitous success, once probability distributions
are read by their information content, not by imagined frequencies. Placed
early on purpose, even though it leans on later results (maximum entropy,
Ch 11).

### 7.1 The gravitating phenomenon [199–200]
- A central distribution toward which many operations gravitate and which,
  once reached, stays stable: φ(x) = (2π)^{-1/2} exp(−x²/2) (7.1). Binomial and
  beta go Gaussian for many trials (Ch 4); posteriors go Gaussian for many data
  (Ch 6). Basis of kinetic theory and statistical mechanics; population
  dynamics; economics (used apologetically).
- Cumulative Φ(x) = ∫_{−∞}^x φ(t)dt = ½[1 + erf(x)] (7.2). Fig. 7.1: the bell
  curve on [−3, 3], peak about 0.4.
- Names "Gaussian" and "normal" are both historical accidents and misleading;
  "central distribution" would carry the right connotations.
- Three derivations follow, each revealing one property.

### 7.2 The Herschel–Maxwell derivation [200–202]
- Herschel (1850): 2D errors (x, y) in a star position. P1: knowing x tells
  nothing about y, so ρ(x,y) = f(x)f(y) (7.3). P2: in polar form the density
  is independent of angle, g(r) (7.4). Hence f(x)f(y) = g(√(x²+y²)) (7.5),
  log[f(x)/f(0)] + log[f(y)/f(0)] = log[f(√(x²+y²))/f(0)] (7.6): a function of
  x plus one of y that depends only on x²+y², so log[f(x)/f(0)] = a x², with a
  < 0 for normalizability: f(x) = √(α/π) exp(−αx²) (7.7); ρ = (α/π)
  exp{−α(x²+y²)} (7.8).
- Maxwell (1860): same argument in 3D gives the Maxwellian velocity
  distribution ∝ exp{−α(v_x²+v_y²+v_z²)}.
- Beauty: two qualitative conditions, incompatible in general, are compatible
  for exactly one distribution. Einstein (1905) got the Lorentz transformation
  the same way. Uses only geometric invariance, no probability theory.

### 7.3 The Gauss derivation [202–203]
- Location θ from n+1 observations, factorized sampling distribution;
  likelihood equation Σ ∂/∂θ log f(x_i|θ) = 0 (7.9). Write log f(x|θ) =
  g(θ − x) = g(u) (7.10); MLE satisfies Σ g′(θ̂ − x_i) = 0 (7.11).
- Demand that the MLE be the sample mean θ̂ = x̄ (7.12). Special sample
  x₀ = (n+1)u, others 0 (7.13): then θ̂ = u, g′(−nu) + n g′(u) = 0; n = 1 gives
  g′ odd, so g′(nu) = n g′(u) (7.14): g′ linear, g = ½au² + b (7.15).
- Result: f(x|θ) = √(α/2π) exp{−½α(x−θ)²} (7.16). Necessary and sufficient
  for (MLE) = (arithmetic mean) (7.17); only the scale α is free.

### 7.4 Historical importance of Gauss's result [203–205]
- Gauss (1809) gave it as a passing remark in an astronomy work; Laplace saw
  its merit and the name stuck. De Moivre (1733) had found the curve by
  accident without seeing its importance.
- Euler (1749), "Great Inequality of Jupiter and Saturn": 75 observations
  over 164 years (1582–1745), eight orbital parameters. Today an 8×8 matrix
  inversion, a minute on a desk computer (algorithm in Ch 19). Euler failed
  because he thought combining observations would "multiply the errors": the
  first devout believer in Murphy's Law (Jaynes). Practitioners knew better:
  Hipparchus averaged star measurements for the precession of the equinoxes;
  averaging was routine by Tycho Brahe's time.
- Daniel Bernoulli (1777): archer shooting at a vertical line; hits should be
  denser near the mark, so treating observations equally (arithmetic mean)
  tacitly says all errors are equally likely. He saw probability ≠ frequency
  (better than Venn and Neyman later), yet failed to see that equal weights
  do not mean a uniform error law. Gauss, 32 years later: MLE = mean picks
  out the Gaussian, not the uniform.
- Laplace (1783) had the Gaussian as limit of the binomial and wanted it
  tabulated, but used exp(−a|x|) (much harder) for errors; still solved
  Jupiter–Saturn (1787) through the principle that combining observations
  improves accuracy. Seeing Gauss in 1809 he understood "in a flash" and gave
  the central limit theorem and the general reduction of observations (1810,
  1812). Not until Einstein did so simple an argument change practice so much.

### 7.5 The Landon derivation [205–207]
- Vernon D. Landon (1941), electrical engineer: circuit noise from very
  different sources (tubes, neon signs, resistors, astrophysical) cannot be
  told apart by any known test; ratio-of-peak-to-RMS style statistics failed.
  So the distribution must be fixed by theory. A hierarchy p(v|σ) with one
  scale σ² = mean square voltage; adding a small independent increment ε with
  any distribution q(ε) should keep the form and only move σ up.
- Convolution f(v′) = ∫ dε p(v′−ε|σ) q(ε) (7.18); expand to second order
  (7.19–7.20) with ⟨ε⟩ = 0; invariance needs f = p + ⟨ε²⟩ ∂p/∂σ² (7.21);
  so ∂p/∂σ² = ½ ∂²p/∂v² (7.22), the diffusion equation; with p(v|σ=0) = δ(v):
  p(v|σ) = (2πσ²)^{-1/2} exp(−v²/2σ²) (7.23).
- An incremental central limit theorem: noise is built by adding small
  pulses one at a time (electron collisions); once Gaussian, it stays Gaussian;
  the result is independent of q(ε) because only the second moment matters
  for the one-time distribution. Higher-order time correlations (power
  spectrum via Wiener–Khinchin; fourth-order correlations) would distinguish
  sources.
- Exercise 7.1: n increments, n → ∞ with n⟨ε²⟩ fixed makes it exact.
  Exercise 7.2: drop ⟨ε⟩ = 0 → Fokker–Planck, drifting solutions
  exp{−(v − aσ²)²/2σ²}.

### 7.6 Why the ubiquitous use of Gaussian distributions? [207–210]
- Little mathematics, a conceptual reorientation. The scientist rarely knows
  the error frequencies; he knows their general magnitude (e.g. mean square
  from the Nyquist thermal noise law). Fit only the first two moments and
  impose nothing else: by maximum entropy (Ch 11) the Gaussian is the honest
  state of knowledge. Using it tells the robot: "I know only two moments; do
  not assume anything else."
- Past noise informs future noise only through features we believe
  reproducible (coarse ones such as mean square). If the full frequency
  distribution were truly known, probability theory agrees with orthodoxy
  (Exercise 7.3: with lots of frequency data p(e|I) → f(e), Bernoulli's
  conjecture), but usually it is not.
- Economics: only rough magnitude known; Gaussian with σ a nuisance
  parameter (Bretthorst 1988: often safest even in physics; a faulty apparatus
  can exceed the Nyquist floor). Bayes' theorem extracts what the data say
  about the noise. Gaussian beaten only with information about the actual
  errors beyond two moments and beyond the data.
- Key sentence: normality was never an assumption
  of physical fact but a valid description of our state of knowledge. The
  reason for using it is that frequencies are *unknown*. Anything else would
  be a gratuitous assumption (Ch 1 desiderata).

### 7.7 Why the ubiquitous success? [210–211]
- Success depends on the estimator and on the errors actually present in the
  one data set at hand; frequencies in imagined other data sets are
  irrelevant unless known and informative about this one. Orthodoxy dwelt on
  imagined data sets, so could not explain the success.
- True statement: for a fixed estimator, its long-run variability is set by
  the long-run error frequencies, if they exist. But nobody showed the
  sampling distribution must equal those frequencies to give good estimates.

### 7.8 What estimator should we use? [211–213]
- Orthodox default: maximum likelihood. No proof it is the most accurate
  even in the long run: two logical gaps. Keynes (1921): the job is the one
  real case, not an imaginary long run.
- Gauss: (MLE) = (sample mean) (7.24) only for the Gaussian; otherwise the
  two differ — which is better? Most models are iid: p(x₁…x_n|μI) = Π f(x_i−μ)
  (7.25). Bayes gives the optimal estimate per data set (posterior mean for
  squared error, median for absolute error); for non-Gaussian models it is a
  linear combination Σ w_i y_i with weights that depend on the data
  configuration, so nonlinear overall.
- Model y_i = μ₀ + e_i (7.27), Gaussian errors (7.28):
  Σ(y_i − μ₀)² = n[(μ₀ − ȳ)² + s²] (7.29), with ȳ = μ₀ + ē and
  s² = ē² − ē̄² (mean of squares minus square of mean) (7.30): only the first
  two moments of the data enter (sufficient statistics), hence only the first
  two moments of the actual noise ē, ē² (7.31) matter.
- The error of the mean is Δ = ȳ − μ₀ = ē (7.32): the average of the actual
  errors in this data set, not an average over a distribution. True whatever
  the errors look like, even if all of it sits in e₁.

### 7.9 Error cancellation [213–215]
- Linear estimate (μ)_est = Σ w_i y_i, w_i ≥ 0, Σ w_i = 1 (7.33);
  Δ² = (Σ w_i e_i)² (7.34), ⟨Δ²⟩ = Σ w_i w_j ⟨e_i e_j⟩ (7.35) = σ² Σ w_i² for
  iid errors (7.36). Write w_i = 1/n + q_i with Σ q_i = 0:
  ⟨Δ²⟩ = σ²(1/n + Σ q_i²) (7.37), minimum σ²/n (7.38) iff all q_i = 0. Uniform
  weights give maximum error cancellation, whatever p(e_i|I) is (unless the
  prior on μ is sharply informative).
- So among sampling distributions that estimate μ by the mean, the Gaussian
  is the one with maximum error cancellation. Answer to de Morgan (Jaynes's
  boxed statement, paraphrased): assigning an independent Gaussian to
  additive noise does not represent error frequencies correctly; it makes
  them irrelevant, in two respects: (1) nothing beyond ē and ē² affects the
  estimate or its claimed accuracy; (2) maximum error cancellation among
  linear estimators.
- Exercise 7.4: correlated errors with covariance C, K = C⁻¹:
  w_i = Σ_j K_ij / Σ_ij K_ij (7.39), ⟨Δ²⟩_min = (Σ_ij K_ij)⁻¹ (7.40).
- de Groot and Goel (1980): only normal distributions have linear posterior
  expectations — but that is about posterior expectations; (7.38) is about
  sampling risk. Open problem: most general sampling distribution that
  estimates location by a linear function.

### 7.10 The near irrelevance of sampling frequency distributions [215–216]
- With parameters fixed during the data set and additive noise
  y_i = f(x_i) + e_i, differences e_i − e_j = y_i − y_j are known from the
  data: the error distribution is known up to one translation e₀. Whether it
  is Gaussian-shaped is visible in the data; the prior frequency expectation
  is made irrelevant by the data. What remains is the likelihood.
- Restated: any error vector with the same ē gives the same estimate of μ;
  same first two moments, same estimates of μ, σ and same accuracy claims,
  whatever the frequency distribution. What matters is whether the error law
  describes our *prior information* about the errors in this data set.
- Do otherwise only with extra information beyond two moments: e.g.
  digitizing errors |e_i| ≤ δ/2 with δ < σ; a truncated model beats the
  Gaussian (see §7.17).

### 7.11 The remarkable efficiency of information transfer [216–218]
- Maximum entropy H = −∫ p log p subject to ⟨e⟩ = α, ⟨e²⟩ = α² + β² (7.41)
  gives the Gaussian (7.42). Prescribing first and second moments and nothing
  else uniquely determines it; inferences then use the noise only through
  those moments. General theorem (later): maxent sampling distributions lead
  to inferences that depend only on the constraints put in.
- Circumstances we have no information about are not used. Rules that
  inject error frequencies as ad hoc assumptions claim something for nothing
  (arbitrary, almost certainly false information); they fail outside a small
  class of problems. Probabilities need not relate to frequencies to be useful.
- Safe and conservative: probability spreads over everything the information
  allows; vague input yields wide posteriors that still contain the truth. It
  misleads only if given false information. Errors assumed too small: false
  accuracy claims and hallucinated effects — de Morgan (1872): attributing to
  the Moon's orbit all the tremors of a shaky telescope. Assumed too large:
  over-conservative claims and blunt perception (real effects dismissed as
  noise). True mean and mean-square: the safest middle course.

### 7.12 Other sampling distributions [218–219]
- Rare special cases: error from a small rotating object at unknown angle,
  e = α cos θ: p(e|I) = [π√(α² − e²)]⁻¹, e² < α² — sharp bound, better
  estimates than the Gaussian even with α unknown. e = α tan θ: Cauchy
  p(e|I) = α/[π(α² + e²)]; orthodoxy calls it pathological; no difficulty for
  Bayes, and instructive.

### 7.13 Nuisance parameters as safety devices [219–220]
- Unknown σ: assuming a value is dangerous folly; let the model admit the
  ignorance by treating σ as a parameter.
- Joint posterior p(μσ|DI) (7.43) rearranges by the product rule to
  p(μ|σDI) p(σ|DI) (7.44); integrating σ out, p(μ|DI) = ∫ dσ p(μ|σDI) p(σ|DI)
  (7.45): a weighted average over σ, weighted by everything known about σ.
- Marginalizing throws nothing away: the robot estimates σ from all the
  evidence and folds it in; if the data pin σ = σ₀, p(σ|DI) → δ(σ−σ₀) and we
  recover the known-σ answer. Onus on us to put every relevant parameter in
  the model; leaving one out cripples the robot (marginalization paradox
  Ch 15, data-pooling paradox Ch 8). Including an unknown, uninteresting
  parameter and integrating it out can improve inference by orders of
  magnitude: it forewarns the robot about a disturbing complication.
- Hazards (machines, drugs, food additives): engineering design or chemistry
  gives far more than any feasible random testing; random experiments learn
  only like √(number of trials). Their real role: guard against completely
  unexpected bad effects (cf. 6.123–6.144).

### 7.14 More general properties [220–221]
- Gauss's argument rests on intuition (why should the best estimate be the
  mean?). The Gaussian's real standing: four mathematical stability
  properties plus one inferential one (mid-20th century):
  (A) a smooth single-peaked function raised to high powers goes Gaussian
  (Ch 6); (B) product of Gaussians is Gaussian; (C) convolution of Gaussians
  is Gaussian; (D) Fourier transform of a Gaussian is Gaussian; (E) maximum
  entropy for given variance, so any operation that discards information but
  conserves variance drives toward the Gaussian (CLT: convolution).
- (A), (E): why the Gaussian is approached; (B), (C), (D): why it is kept.

### 7.15 Convolution of Gaussians [221–222]
- φ(x−μ|σ) = σ⁻¹φ((x−μ)/σ) = √(w/2π) exp{−½w(x−μ)²}, weight w = 1/σ² (7.46).
  Product (7.47), complete the square (7.48) with
  x̂ = (w₁μ₁ + w₂y − w₂μ₂)/(w₁+w₂); integrate x:
  ∫ dx φ(x−μ₁|σ₁) φ(y−x−μ₂|σ₂) = φ(y−μ|σ) (7.49), μ = μ₁+μ₂,
  σ² = σ₁² + σ₂²: means and variances add.

### 7.16 The central limit theorem [222–224]
- Cumulants (Appendix C). Editor's Exercise 7.5 (an editor's note, not
  Jaynes): Jaynes never derives the CLT in this section; he derives its only
  known exception. Sketch: characteristic function φ(α) = ∫ f e^{iαx} (7.50),
  n-fold convolution h_n (7.51), [φ(α)]ⁿ = exp{n(C₀ + iαC₁ − α²C₂/2 + …)}
  (7.52); dropping cumulants above C₂ gives
  h_n(y) ≈ (2πnσ²)^{-1/2} exp{−(y − n⟨x⟩)²/2nσ²} (7.53). Asks when this is a
  good approximation and whether it holds for ratios of probabilities.
- Probability densities: Z_i = 1, Fourier transforms converge (7.54); works
  for discrete, continuous, mixed. Sum y = x₁ + x₂: cumulative (7.56),
  density f(y) = ∫ dx₁ f₁(x₁) f₂(y − x₁) (7.57) = f₁ * f₂; by induction
  h_n = f₁ * … * f_n (7.58). Characteristic functions (7.59–7.60) turn
  convolution into multiplication: h_n(q) = (1/2π) ∫ dα [φ(α)]ⁿ e^{−iαq}
  (7.61–7.62); the mean x̄ = q/n has density n h_n(n x̄) (7.63).
- Which distribution has the mean of n observations distributed like one
  observation? φⁿ(α/n) = φ(α), i.e. n log φ(α) = log φ(nα) (7.65), so
  log φ(α) = Cα for α > 0 (7.66), φ(α) = exp{iαθ − k|α|} (7.67):
  p(x|I) = (1/π) k/[k² + (x−θ)²] (7.68), the Cauchy distribution (median θ,
  quartiles θ ± k). Averaging Cauchy data does not help at all.

### 7.17 Accuracy of computations [224–227]
- Programmer's trade-off: misleading inaccuracy vs wasted precision (double
  precision on a big machine when nobody needs it). Probability results
  seldom need more than three figures; aim for four reliably.
- Sum S = Σ_{n=1}^N a_n of N terms of order unity (7.69), each digitized to
  increment ε (10⁻⁶ for six decimals; 2⁻¹⁶ = 1/65536 for 16 bits). Worst case
  Nε/2 — enormously unlikely (Euler's mistake). Errors cancel, net grows like
  √N: almost all error vectors have about the same cancellation (a
  combinatorial fact behind the √N rule).
- Uniform error on (−ε/2, ε/2): variance ε²/12 (7.70); S has variance
  Nε²/12. P(|error| > ε√N) = 2[1 − Φ(3.46)] ≈ 0.0006 (7.71), ε√N being
  √12 = 3.46 standard deviations. 1% chance beyond 0.74ε√N (2.58 sd). For
  four figures with 99%: 0.74ε√N ≤ 10⁻⁴N, ε < 1.35×10⁻⁴√N (7.72).
- Surprise: N = 100 roughly equal terms need only three-figure accuracy in
  each term for virtual certainty of four figures in the sum. Proviso: errors
  must be logically independent; with correlations (knowing e₁ tells about
  e_n) the CLT fails (Exercise 7.7: positive correlation can make the sum's
  error much larger). Exercise 7.6: Fourier series Σ a_n sin nθ.
- Orthodox textbook (McClave and Benson 1988, p. 99): "retain twice as many
  decimals in s² as you want in s" — wrong, since δs/s = ½ δ(s²)/s²: four
  significant figures in s² give s to better than four. And their n/(n−1)
  factor in "s²" makes four-figure accuracy a joke even at n = 100.

### 7.18 Galton's discovery [227–229]
- Rescaled convolution: ∫ dx φ(x|σ₁) φ(y − ax|σ₂) = φ(y|σ), σ = √(a²σ₁² +
  σ₂²) (7.73–7.74). Galton (1886): heights of adult males in England roughly
  Gaussian, μ = 68.1 in, σ = 2.6 in (7.75). Midparent
  h_mid = ½(h_father + 1.08 h_mother) (7.76); 928 adults from 205 midparents.
  Children of tall parents are tall but spread, less than the whole
  population's ±σ.
- Why the population's spread does not grow: reversion (children of tall
  parents taller than average, shorter than their parents). Systematic
  reversion balances random spreading; a constant overall distribution hides
  a time-dependent game of selection, drift and spreading.
- Parents' deviation x ~ φ(x|σ₁), children of midparent x spread as
  φ(y − ax|σ₂); stability needs σ = σ₁: a = ±√(1 − σ₂²/σ₁²) (7.77). a may be
  negative (alternating generations); |a| > 1 explodes (would need σ₂² < 0);
  boundary σ₂ = 0, |a| = 1: every sub-population breeds true ("unit root").
- Oversimplified but historically decisive; its freedom from nonessential
  detail was its merit. Galton's age used probability and frequency
  interchangeably; harmless here because his data were frequencies (Ch 9:
  with lots of frequency data, probability ≈ frequency).
- Exercise 7.8: redo with four variables (father, mother, son, daughter);
  class project for physicists and biologists together (fruit flies, plants).
- Einstein (1905): Boltzmann exp(−E/kT), E = u + mv²/2, Gaussian in
  velocity; diffusion p(y|xt) ∝ exp{−(y−x)²/4Dt} (7.78) countered by drift
  from forces −∇u. Galton's (7.77) is the logical twin of D = λkT
  (diffusion coefficient, mobility, temperature): equilibrium as a balance
  of random spreading and systematic counter-drift.

### 7.19 Population dynamics and Darwinian evolution [229–231]
- If reversion does not satisfy (7.77), or short people have fewer children,
  the distribution drifts: a mechanism for evolution (Galton was Darwin's
  cousin).
- Astronomers (Laplace, Gauss) treated telescope vagaries as "error law" to
  be eliminated; a telescope maker studies those errors with a star as a
  fixed target: one man's noise is another man's signal. Noise can be the
  phenomenon of interest, first seen clearly in biology.
- Biometrika (Pearson and Weldon, 1901), Weldon's opening editorial: natural
  selection needs individual differences; the first step is estimating the
  frequency of deviations. Morphologists averaged variation away as noise;
  Weldon saw individual variations as the engine of evolutionary change.
  (Mutation mechanisms were unknown; they expected gradual change.)

### 7.20 Evolution of humming-birds and flowers [231–233]
- Beak-length "noise"; a long-beak mutant reaches nectar in deeper flowers
  and feeds its young better. Two-way: a deep-flower mutant is visited
  preferentially by long-beaked birds, so its pollen goes to the right
  flowers. Positive feedback over millions of years → bird–flower symbiosis
  that looks designed. Short-beaked birds survive on shallow flowers;
  equilibrium of coupled populations; with independent breeding, eventually
  two species.
- Einstein independently: thermal fluctuations are the engine of
  irreversible processes, not noise to average out; today the
  fluctuation–dissipation theorems (derived from maxent in Ch 11) generalize
  Galton and Einstein; Nyquist's law was the first in physics.
- Many still miss this: biologists who invoke the second law for evolution,
  physicists who modify equations of motion for the second law. Natural
  selection is a different process from the second law; man can suspend or
  reverse it (wars, medicine, dog breeding) but not the second law; the
  second law always runs the same way, evolution does not (Gould). Same
  mutations, different environments (heat loss: good in Brazil, fatal in
  Finland), different creatures.

### 7.21 Application to economics [233–234]
- Analogy for economic equilibrium: "turbulence" of individual behaviour as
  the engine driving macroeconomic change toward Adam Smith's equilibrium;
  Keynes (1936) "animal spirits" saw the turbulence but not its role in
  keeping the economy moving. The equilibrium is never reached because of
  exogenous variables on the same time scale: wars, droughts, taxes,
  tariffs, bank reserve requirements, …
- Small disturbances: independent decisions (buy a car or save) should
  average out by √N into small ripples; but a slight common influence (a
  month of bad weather, a 1% interest change) can pull many agents into
  phase: organized waves. Positive feedback, as with birds and flowers; the
  macroeconomy may be inherently unstable for reasons unrelated to
  capitalism or socialism: no restoring force, or a small event starting an
  oscillating limit cycle (business cycles?). Restoring equilibrium needs
  erratic individuals to spread the phases again: contrarians may be
  necessary for a stable economy. Economic data are hard because the rules
  keep changing; entropy and probability as logic should predict
  instability conditions, as in physics and meteorology. A wise government
  might prevent phase locking, as trading suspensions damp stock swings.

### 7.22 The great inequality of Jupiter and Saturn [234–235]
- Halley (1676): Jupiter's mean motion (30.35°/yr) accelerating, Saturn's
  (12.22°/yr) decelerating: Jupiter drifting toward the Sun, end of the world.
  Euler, Lagrange, Lambert failed. Euler's 75 inconsistent equations in 8
  unknowns: C(75, 8) ≈ 1.69 × 10¹⁰ (7.79) ways to pick eight, 16 billion
  different estimates; he got two unknowns reasonably and won the French
  Academy prize (1749).
- Laplace (born 1749) solved it in 1787 with probability theory: the drift
  is part of an ~880-year oscillation from a near resonance,
  2 × (Saturn's period) ≈ 5 × (Jupiter's period) (7.80): 2·360/12.22 = 58.92
  yr vs 5·360/30.35 = 59.32 yr (7.81), difference 0.66% in Halley's time and
  shrinking. Jupiter reversed as predicted; the first half-cycle observed by
  man ends about 2012. Laplace "saved the world".

### 7.23 Resolution of distributions into Gaussians [235–236]
- A Gaussian frequency distribution is loose evidence (far from proof) of
  equilibrium. Quetelet (1835, 1869) erred twice: (1) normal data ⇒
  homogeneous population; (2) non-normal ⇒ inhomogeneity, to be resolved into
  Gaussian sub-species. Galton corrected (1): by (7.73) a Gaussian can be an
  overlap of narrower Gaussians; such subpopulations are artifacts (like sine
  waves of a Fourier transform) unless shown to be real; Galton measured the
  widths. (2) is not wrong, but ambiguous without extra prior information.
- Problem: find f(x) ≥ 0 with ∫ dx φ(y − x|σ) f(x) = g(y) (7.82). Not unique
  in general; perhaps unique for fixed kernel width σ.

### 7.24 Hermite polynomial solutions [236–238]
- Rescaled Hermite polynomials: φ(x − a)/φ(x) = exp{xa − a²/2} = Σ R_n(x)
  aⁿ/n! (7.83); Rodrigues form (7.84); R₀ = 1, R₁ = x, R₂ = x² − 1,
  R₃ = x³ − 3x, R₄ = x⁴ − 6x² + 3; H_n(x) = 2^{n/2} R_n(x√2). Orthogonality
  ∫ R_m R_n φ = n! δ_mn (7.85); key property ∫ dx φ(y − x) R_n(x) = yⁿ (7.86).
- So for g(y) = Σ a_n yⁿ (7.87): f(x) = Σ a_n σⁿ R_n(x/σ) (7.88), unique for
  entire g. Expanding R_n (7.89–7.90): f(x) = Σ_m (−1)^m σ^{2m}/(2^m m!)
  g^{(2m)}(x) = g − (σ²/2)g″ + (σ⁴/8)g⁗ − … (7.91). As σ → 0, f → g. First
  two terms = "edge detection" in image reconstruction; broader kernel needs
  more fine derivatives. But: is f ≥ 0? Is it stable under small changes of
  g? What if g is piecewise continuous (rectangular)?

### 7.25 Fourier transform relations [238–239]
- With F(k) = ∫ f e^{ikx} (7.92): exp{−k²σ²/2} F(k) = G(k) (7.93). If g has
  a jump, G falls off like 1/k, so F blows up like exp{+k²σ²/2}/k: violent
  oscillations; discontinuous first derivative (triangle): k⁻²; any
  discontinuity in any derivative: no physically acceptable f; the formal
  (7.91) degenerates into derivatives of delta functions.
- Quetelet's real goal, a discrete mixture g(y) = Σ a_j φ(x − x_j), needs F
  not to decay, so G must fall like exp{−k²σ²/2}: g must be at least as
  smooth as a Gaussian of width σ.
- Practical difficulty: empirical g is only finitely many noisy values; many
  smooth fits, wildly different f by (7.88)/(7.91). No definite solution as an
  inversion; finding the mixture is itself an inference problem, a hierarchy
  of subproblems.

### 7.26 There is hope after all [239–240]
- As Bayesian inference rather than inversion, Quetelet's goal is nearly
  realized: Sivia and Carlile (1992) resolved noisy data into up to nine
  Gaussian components (molecular excitation lines). Many still confuse
  inversion with inference; "generalized inverse" problems become a
  straightforward Bayesian exercise once the (hitherto unmentioned) prior
  information is specified.
- For entire g, over what σ is (7.88) non-negative? σ → 0: f → g ≥ 0;
  σ → ∞: impossible if g has structure finer than σ. Exercise 7.9: conjecture
  a functional σ_max[g] with f ≥ 0 iff 0 ≤ σ < σ_max (hint: 7.91).
- So Quetelet–Galton's goal was ambiguous: a smooth non-Gaussian can come
  from many superpositions of different widths; subpopulations mean nothing
  biologically without prior information that that width is real.

### 7.27 Comments [240–242]
#### 7.27.1 Terminology again [240–242]
- The field is cursed with bad terminology; electrical engineers fix theirs
  by committee (megacycles → megahertz overnight); probability has no central
  authority, so only tentative suggestions.
- "Normal distribution": Karl Pearson (1920) claimed it (to dodge the
  Gauss–Legendre priority quarrel), Seal (1967) credits Galton; but Gauss
  (1823) already called X′Xβ = X′y for y = Xβ + e the "normal equations"
  (normal = perpendicular: least distance from a point to a plane), and the
  constant-density ellipsoid the "normal surface"; the name drifted to the
  distribution. Colloquial "normal" = standard, sane: implies other
  distributions are abnormal. In fact the Gaussian is the abnormal one, with
  unique properties; experience with it misled people into thinking methods
  like confidence intervals work for others too.
- "Gaussian": Stigler's (1980) law of eponymy, no discovery is named for its
  discoverer: Laplace knew its properties when Gauss was six; de Moivre found
  it before Laplace was born; Gauss's 1809 derivation (7.16) popularized it.
- "Central distribution" fits: the stable, equilibrium form toward which
  others gravitate (large-number limit, convolution, stochastic
  transformation) and which is kept under even more transformations.
  Boltzmann (1870s): collisions bring a Maxwellian; Kennard (1938): once
  reached it persists in any conservative force field without collisions.
- Jaynes still says "Gaussian": priority no longer matters, it carries no
  value judgment (loaded names like "unbiased", "admissible", "uniformly
  most powerful" cause confusion), and scientists all know it.
- Boltzmann distribution, exponential in energy, is Gaussian in velocities;
  general tendency toward it is a maxent property (Ch 11): repeated
  transformations that discard information but conserve some quantities
  tend to the maxent distribution under those constraints. CLT is the case
  of repeated convolution conserving first and second moments.
- "Central limit theorem": Pólya (1920) meant central to probability theory
  (German: Über den zentralen Grenzwertsatz der
  Wahrscheinlichkeitsrechnung, no ambiguity); students read "central limit".
  Happily, "limit toward a central distribution" is the right picture.

#### Footnotes worth keeping [p. 242 and endnotes]
- 1: any exp{−ax²} is called a Gaussian function.
- 2: Einstein's postulates (same laws for all moving observers; same speed
  of light) contradictory in general, compatible for one transformation law.
- 3: Murphy's Law. 4: ten errors with the same sign: (0.5)⁹ ≈ 0.002.
- 5: the universal noise ("grass" on an oscilloscope, the hiss and snow of a
  TV on an unused channel) is amplified thermal noise from the antenna.
- 7: Landon's original case was g(ε) = [π√(a² − ε²)]⁻¹, an added sinusoid of
  unknown phase; he had found the Fokker–Planck equation independently.
- 8: second-order correlations are universal, fourth-order are not:
  arguments that Maxwell demons are impossible because thermal radiation is
  universal fail; Hanbury Brown–Twiss interferometer (1956) is such a
  fourth-order "demon" measuring star diameters.
- 9: Nyquist: V² = 4kTR Δf; at 300 K, about 4 × 10⁻¹⁵ W per MHz; weaker
  signals are lost unless prior information about the signal is used
  (Bretthorst 1988, Part 2).
- 10: further information (fourth moment, upper bound) → generalized maxent
  noise distributions (Gray and Gubbins 1984, Zellner 1988).
- 11: Feller, in that speech, scolded those who confuse the long run with the
  individual case, yet judged individual inferences by long-run properties.
  Outside the Gaussian, an estimator optimal over all data sets can be poor
  for this one: different data sets call for different estimators
  (sufficiency, ancillarity, Fisher, Ch 8); Bayes picks the best for each
  data set automatically. 12: try it on the Cauchy p(y|μI) = π⁻¹/[1+(y−μ)²]
  (7.26).
- 13: "uncontrolled" errors are not "undetermined by anything" (mind
  projection fallacy), only not determined by what the experimenter
  controls or observes.
- 15: sufficient statistics exist exactly for maxent-generated families; the
  statistics are the constraints (Ch 8). 16: probabilities may relate to
  frequencies; whether they do depends on the problem (Galton; Ch 9).
- 18: delta functions are legitimate (Appendix B; Lighthill 1957, Dyson 1958).
- 20: "unit root" economics; Keynes's stickiness of prices and wages; Sims
  (1988) Bayesian view. 21: heights in developed nations rose over 200
  years, usually credited to nutrition; differential fertility would be true
  Darwinian drift; more research needed.
- 22: evolution by discrete steps (Fisher 1930), neo-Darwinism; steps small,
  so gradualism works pragmatically. 23: 1993 ad, "Specific purpose" of the
  sickle-billed humming-bird, spun into a DNA polymerase ad.
- 24: invoking the second law for evolution goes the wrong way: primordial
  soup has higher entropy; living matter obeys thousands of extra
  constraints; removing constraints raises entropy (Gibbs). 25: Liouville's
  theorem implies, not contradicts, the second law (Jaynes 1963b, 1965;
  muscle efficiency 1989). 26: random drift also operates (parrots' colours);
  Tax (1960) Evolution After Darwin; Dawkins (1987).
- 27: the Ch 19 algorithm (19.24, 19.37) is in effect a weighted average over
  Euler's billions of estimates, with optimal weights.
- 28: Andrews and Mallows (1974); Titterington, Smith and Makov (1985).
- 29: ad hoc mixture programs (ad: "Dr Smith found two peaks… Dr Jones found
  three"), unstable as noise grows; a Bayesian program (Bretthorst 1988)
  degrades gracefully, relaxing to the prior.

Chapter 8, Sufficiency, ancillarity, and all that, begins on p. 243.
