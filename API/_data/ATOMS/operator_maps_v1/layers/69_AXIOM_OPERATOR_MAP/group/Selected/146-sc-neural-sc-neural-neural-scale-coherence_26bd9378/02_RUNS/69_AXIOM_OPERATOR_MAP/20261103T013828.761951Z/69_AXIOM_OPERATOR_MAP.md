## Your questions

- standing_focus_checks
- most_important_unasked_things
- memos
- processes
# Axiom operator map: SC-NEURAL

> Source `146_SC-NEURAL_SC_NEURAL_Neural_Scale_Coherence.md` · SHA-256 `26bd9378f81e304c6d4c2cb3986b37487602cadfdb96fb91f7d6b566a7bf938b` · deepseek:deepseek-chat

**Status: AI analysis for review.** No canon, physical, mathematical, psychological, or theological claim is promoted by this output.

A scale-definition node asserting that at the neural scale coherence means synchronized neural activity and binding, formalized as chi(neural) = neural_integration = Phi. It aggregates IIT Phi, graph-theoretic small-world measures, Kuramoto-style phase synchrony, transfer entropy and Granger causality, criticality/metastability, and Tononi-Sporns-Edelman neural complexity, then asserts a binding-requires-coherence argument and a Neural-to-Individual emergence formula. Status is FW_EXTENDED / scale_definition with test route DATA_REQUIRED; no bridge is admitted by the page itself.

## Lens map

### Physics

- **Status:** `formal_analogue`
- **Confidence:** medium
- **Reason:** The equations (Kuramoto coupling, spectral coherence, transfer entropy) are legitimate dynamical-systems operators, but the note's identification of 'coherence' with chi_N and then with Phi is left as a naming equation rather than a measurement protocol. No state space, observable, constraints list, or falsifying experiment is specified against a specific brain system, so the mapping is formal analogue, not native.

#### Phase synchronization of neural oscillators

- Symbol/equation: `dphi_i/dt = omega_i + sum_j K_ij sin(phi_j - phi_i); r = (1/N)|sum_j e^{i phi_j}|`
- Input: set of neural oscillators with natural frequencies omega_i and coupling matrix K_ij
- Transformation: coupled phase evolution; global order parameter r computed from phases
- Output: phase-locked ensemble (r approaching 1) or desynchrony (r approaching 0)
- Invariant/constraint: phase coupling topology K_ij and oscillation frequency band fixed during a trial
- Domain/scale: neural ensembles, milliseconds to seconds; classical dynamical systems applied to biological tissue
- Source quote: “Neurons as coupled oscillators with natural frequency $\omega_i$ and coupling $K_{ij}$. Above critical coupling, synchronization (coherence) emerges.”

#### Spectral coherence between regions

- Symbol/equation: `C_xy(f) = |S_xy(f)|^2 / (S_xx(f) S_yy(f))`
- Input: LFP time series from two regions x and y
- Transformation: cross-spectral density normalized by auto-spectra
- Output: coherence value in [0,1] at frequency f
- Invariant/constraint: stationarity assumed over the analysis window
- Domain/scale: regional mesoscale, 1-100 Hz, LFP
- Source quote: “Local field potentials (LFPs) reflect summed synaptic activity. LFP coherence between regions indicates neural coherence”

#### Directed information flow (transfer entropy)

- Symbol/equation: `T_{j -> i} = H(X_i^{t+1} | X_i^t) - H(X_i^{t+1} | X_i^t, X_j^t)`
- Input: simultaneously recorded time series X_i, X_j
- Transformation: conditional entropy contrast via time-lagged prediction
- Output: directed influence estimate j to i
- Invariant/constraint: temporal ordering of samples; stationarity
- Domain/scale: regional to whole-brain, tens to hundreds of ms lag
- Source quote: “Measures causal influence from region $j$ to $i$. Directed coherence (one region driving another).”

#### Criticality power-law divergence

- Symbol/equation: `chi_N ~ |T - T_c|^{-gamma}`
- Input: control parameter T (a neuronal excitability proxy)
- Transformation: measurement of a susceptibility-like quantity across T
- Output: divergent susceptibility near T_c
- Invariant/constraint: critical point T_c and exponent gamma fixed
- Domain/scale: neural network to whole brain
- Source quote: “Neural systems may operate near a critical point - maximizing information transmission and coherence range:”

**Nearest overclaim:** Equating the chi-field formalism to a uniquely identified physical field, and treating criticality as demonstrated rather than hypothesized.

### Mathematics

- **Status:** `formal_analogue`
- **Confidence:** medium
- **Reason:** The mathematical objects are standard (IIT Phi, graph metrics, complexity measures). However the central equality chi(neural) = neural_integration = Phi is an assertion of identity between three independently defined quantities, and the note itself flags it as audited under EMPIRICAL_OR_PROTOCOL / DATA_REQUIRED. No derivation shows the three are the same functional.

#### IIT minimum-information partition (Phi)

- Symbol/equation: `Phi = min_cut [ I(whole) - I(parts) ]`
- Input: a system with a specified mechanism set and transition probabilities
- Transformation: minimization over bipartitions of integrated information
- Output: scalar Phi
- Invariant/constraint: partition family and causal model fixed
- Domain/scale: abstract causal system; computational cost explodes with system size
- Source quote: “$$\Phi = \min_{cut} [I(\text{whole}) - I(\text{parts})]$$”

#### Graph clustering coefficient and global efficiency

- Symbol/equation: `C_i = 2 e_i / (k_i (k_i - 1)); E_global = (1/(N(N-1))) sum_{i!=j} 1/d_ij`
- Input: graph G = (V, E) of regions and functional edges
- Transformation: local clustering and distance-based efficiency
- Output: local and global coherence scalars
- Invariant/constraint: graph fixed under analysis window
- Domain/scale: abstract networks; brain graph at region resolution
- Source quote: “Brains are "small-world" networks: high clustering + short path lengths. This balances local and global coherence.”

#### Tononi-Sporns-Edelman neural complexity

- Symbol/equation: `CN = sum_k [ H(X^k) - (1/N) H(X) ]`
- Input: subset entropies of a system's parts
- Transformation: sum of difference between subset entropy and mean whole-system entropy over subset sizes
- Output: complexity scalar peaking at intermediate values
- Invariant/constraint: subsets chosen by size k
- Domain/scale: abstract stochastic system
- Source quote: “Measures how much a system's parts are both differentiated and integrated - key coherence property.”

#### Dual-integral formulation of neural coherence

- Symbol/equation: `chi_N(t) = int int_Omega Phi_local(x,t) C(x,y,t) Phi_local(y,t) dx dy`
- Input: local integration density and coherence kernel over brain volume
- Transformation: bilinear spatial kernel integration
- Output: chi_N scalar
- Invariant/constraint: kernel C(x,y,t) defined
- Domain/scale: whole-brain, mesoscale to macroscale
- Source quote: “$$\chi_N(t) = \int_{\Omega_{brain}} \Phi_{local}(x,t) \cdot C(x,y,t) \cdot \Phi_{local}(y,t) \, dx \, dy$$”

**Nearest overclaim:** The proof that binding requires coherence is asserted rather than derived; step 5 (functional connectivity with temporal precision = synchrony = coherence) is a definitional slide, not a theorem.

### Language

- **Status:** `interpretive_bridge`
- **Confidence:** medium
- **Reason:** This is a definitional stipulation with an implicit philosophical premise (that experiential unity tracks neural unity). It is not a linguistic operation proper, but it is a real operation on the framework's vocabulary.

#### Term redefinition (coherence := synchrony := binding)

- Symbol/equation: ``
- Input: ordinary-language words coherence, synchrony, binding
- Transformation: equated in the sentence coherence = synchronized neural activity, binding
- Output: single technical referent for coherence in the framework
- Invariant/constraint: does not distinguish existing scientific senses (spectral coherence, phase synchrony, feature binding)
- Domain/scale: terminology at the scale-definition level
- Source quote: “At neural scale, coherence = synchronized neural activity, binding.”

**Nearest overclaim:** Treating the triple equation as one operation when it packs three distinct scientific terms (spectral, phase, feature binding) under one label.

### Consciousness

- **Status:** `formal_analogue`
- **Confidence:** low
- **Reason:** The note imports IIT without defense and slides from Phi measures integration to Phi is neural_integration = coherence, then to a theorem that unified conscious experience requires chi_N above a critical value. IIT identity claim is contested in philosophy of mind; that alone caps confidence at low and blocks a native mapping.

#### IIT integrated-information identification with experience

- Symbol/equation: `Phi = min_cut [ I(whole) - I(parts) ]; IIT axioms: existence, composition, information, integration, exclusion`
- Input: causal structure of a system
- Transformation: min-cut over candidate partitions
- Output: Phi as an index proposed to be identical with consciousness
- Invariant/constraint: requires committing to IIT identity thesis
- Domain/scale: abstract system up to whole brain; scale-invariant claim in IIT
- Source quote: “# Integrated Information Theory (IIT)

**Phi Definition:**”

**Nearest overclaim:** The Proof: Binding Requires Coherence treats a philosophical premise (unified experience = integration) as a lemma, then concludes no coherence means no unified experience, which is a premise, not a derivation.

### Emotion

- **Status:** `no_mapping`
- **Confidence:** high
- **Reason:** The node contains no operation on affective states. It discusses frequency bands, metabolic cost, and thermodynamic dissipation, but never refers to valence, arousal, or feeling; the words relaxed attention and consciousness for gamma are not an emotion operation.

**Nearest overclaim:** None present in the note; the risk is downstream readers inferring that coherence means emotional wellbeing.

### Logic

- **Status:** `formal_analogue`
- **Confidence:** medium
- **Reason:** The logical skeleton is valid as an implication only if the definitional equalities in steps 2-5 are accepted; the proof establishes a necessary-condition claim but nothing about sufficiency.

#### Conditional consistency check

- Symbol/equation: `If (premises of the displayed conditionals) then (displayed form)`
- Input: stated premises in the math ledger
- Transformation: Lean/Z3 consistency check
- Output: satisfiability / formal consistency of the exhibited conditional
- Invariant/constraint: premises as written
- Domain/scale: formal syntax
- Source quote: “Automated formal verification tests consistency of the displayed formal conditional under specified premises. It does not certify unstated physical or theological bridges.”

#### Binding argument as implication chain

- Symbol/equation: ``
- Input: steps 1-5 of the binding proof
- Transformation: each step presupposes a definitional slide
- Output: conclusion binding requires coherence
- Invariant/constraint: only as strong as the weakest definitional slide
- Domain/scale: argument structure
- Source quote: “5. Functional connectivity with temporal precision = synchrony = coherence.
6. Therefore, binding requires coherence.”

**Nearest overclaim:** Presenting the sequence as a theorem when it is a chain of definitional stipulations plus one empirical premise (binding requires integration).

## Cross-lens audit

### Direct Mappings

- {'from': 'physics phase synchronization', 'to': 'mathematics dual-integral formulation', 'mapping': 'order parameter and LFP spectral coherence supply the kernel C(x,y,t) in the chi_N integral', 'status': 'formal_analogue'}
- {'from': 'consciousness IIT Phi', 'to': 'mathematics IIT Phi', 'mapping': "Phi is single-sourced; the note's bridge is to the framework label chi (neural_integration)", 'status': 'formal_analogue'}
- {'from': 'logic binding argument', 'to': 'consciousness binding claim', 'mapping': 'the binding-requires-coherence argument is the logical spine for chi_N as a consciousness index', 'status': 'interpretive_bridge'}

### Proposed Bridges

- {'name': 'chi-field identity bridge', 'from': 'physics neural coherence (synchrony/integration)', 'to': 'consciousness unified experience', 'premise_needed': 'IIT identity thesis that integrated information IS experience, plus a specific definition of unified experience that maps to chi_N above a critical value', 'confidence': 'low'}

### Conflicts

- {'conflict': 'The node names chi_N = neural_integration = Phi but also defines Phi via IIT minimum-information partition. These two constraints can produce different values on the same system; the note shows naming, not equality.', 'severity': 'high'}
- {'conflict': 'Coherence is used for at least three distinct measurable quantities: spectral coherence C_xy(f), order parameter r, and IIT integrated information Phi. The scale-definition claim that they are all coherence suppresses the distinctions.', 'severity': 'high'}
- {'conflict': 'The note claims a theorem (proof square) for binding requires coherence, but step 5 is a definitional identification, not a derived consequence.', 'severity': 'medium'}

### Missing Definitions

- A measurable definition of chi_N above chi_crit that could be computed independently of the conclusion it supports
- A definition of unified experience that is not itself derived from integration
- Explicit statement of which philosophical identity premise licenses the IIT to consciousness step

### Priority Tests

- Pre-registered test: measure order parameter r, LFP spectral coherence, and perturbational PCI in the same subjects across anesthesia-waking transitions; test whether they diverge
- Compute IIT Phi for a stated neural mass model and compare to the dual-integral chi_N on the same model; report any discrepancy
- Test the criticality divergence chi_N ~ |T-T_c|^-gamma in awake vs anesthetized cortex with those measurements and controls
- Falsification search: identify any case with high chi_N (by the operational definition) and no reported binding

## Axiom Black fields

- Primary operation: Defines a scale-level term: neural coherence is stipulated to mean synchronized/integrated neural activity, operationalized provisionally as chi_N and identified provisionally with IIT Phi.
- Operation badges: scale_definition, FW_EXTENDED, DATA_REQUIRED, formal_analogue, interpretive_bridge_pending
- Warning badges: equating_three_quantities_by_name, IIT_identity_assumed, proof_is_definitional_slide, no_empirical_premise_adjudication, no_emotion_mapping
- Boundary: SC-NEURAL defines what the framework will call neural coherence and lists candidate formalizations, but does not establish that chi_N, Phi, and phase synchrony are the same quantity, does not prove that coherence is either necessary or sufficient for binding, and does not admit any bridge to theology or to empirical fact.
