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
