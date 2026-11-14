# ISOMORPHIC EVENT SEARCH — Result
**Author: Opus 5.5 | Landauer Boundary Paper | POF 2828 | Nov 6, 2026**
**Answers:** ADDENDUM_ISOMORPHIC_EVENT_SEARCH (Fable)
**Register: build. Grades per Book Zero.**
**Formal anchor:** `LedgerSettlement.lean` in this folder (compiled; `settle`, `wipe`, `finite_memory_forces_erasure`)

---

## 0. Verdict up front

1. **The six criteria contradict each other as written** (criteria 3 and 5).
   That has to be repaired before any event can pass (§1).
2. With the repair, **one real, measured event meets all six:**
   **quantum error correction run by an external controller that keeps the
   syndrome log** (§3). Its operational graph is the same as the
   provenance-preserving settlement graph (`settle` in the Lean file),
   node for node.
3. **The Sun–Earth system** meets five of six and fails criterion 6. It is
   the large-scale witness, and followed upstream it ends at the one
   boundary condition physics leaves unexplained: the **Past Hypothesis**
   (§4).
4. **The Landauer asymmetry these events show is the same as the
   *corrected* thesis.** The cost is real, and it is paid at the external
   node, not by the receiver.
   - **No physical event supports the original thesis** that grace pays
     no cost at all.
   - The witness confirms "grace pays, from outside the receiver."
   - The witness disconfirms "grace is Landauer-free."
5. **Strictly, the event is a one-way isomorphism.**
   - The structure maps, and physics → theology yields predictions (§5).
   - Theology → physics yields no new physics.
   - By the addendum's own definition, that makes it an **isomorphism of
     structure, not yet of prediction**. I say so rather than round up.

---

## 1. The criteria break before the search starts

- **Criterion 3:** the closed system's entropy decreases locally.
- **Criterion 5:** the operation is state-CREATING (expanding possibilities),
  not state-MERGING.

In thermodynamics, entropy is S = k ln Ω, where Ω is the number of
accessible microstates.
- **Lowering the system's entropy is reducing Ω.** That is merging states.
- That is exactly the operation Landauer prices. A local entropy decrease
  *is* a reset.
- No physical event can satisfy 3 and 5 under these definitions.

**The repair.** "Expanding possibilities" can only mean expanding the
system's **capacity to act**, not its microstate count.
- That capacity is **exergy** (free energy, capacity for work). A system
  with fewer microstates and more free energy can *do* more.
- A charged battery has lower entropy and more possibilities than a flat
  one.

**Restated criteria:**

| # | Criterion |
|---|---|
| 3′ | The receiver's entropy decreases locally, i.e. a **reset happens to the receiver** |
| 5′ | The operation **increases the receiver's exergy** (capacity) and **does not destroy the record of the prior state**. It merges microstates without merging *history* |

Point 5′ is the important one. It is the distinction the folder worked out
today: `wipe` versus `settle`. The receiver's state is reset, and the
history is kept somewhere. **Criterion 6 then tells you where the history
lives: with the source.**

---

## 2. Scorecard

✓ = meets, ✗ = fails, ~ = partial.

| Candidate | 1 no self-repair | 2 external writer | 3′ local reset | 4 cost at source/env | 5′ exergy up, history kept | 6 reversible only from source side | Verdict |
|---|---|---|---|---|---|---|---|
| **QEC with external controller + kept syndrome log** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **Best fit, §3** |
| **Sun–Earth (photosynthesis, the biosphere)** | ✓ (with caveat) | ✓ | ✓ | ✓ | ~ (exergy yes; no history record) | ✗ | **Large-scale witness, §4** |
| Maxwell-demon feedback (Toyabe 2010; Koski 2014) | ✓ | ✓ | ✓ | ✓ | ~ | ✓ (demon holds the record) | Strong on 6; same family as QEC |
| Laser cooling / optical pumping | ✓ | ✓ | ✓ | ✓ (scattered photons) | ✗ (no record kept) | ✗ | `wipe` paid by the environment, not `settle` |
| Heat-bath algorithmic cooling | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | Same as above |
| Living cell / DNA repair | ~ (internal template) | ✓ (food, light) | ✓ | ✓ | ✓ (template = record) | ✗ (record is internal) | Close; record is on the wrong side |
| Embryonic development | ~ | ✓ | ✓ | ✓ | ~ | ✗ | Analogous |
| Stellar nucleosynthesis | ✗ (self-driven by gravity) | ✗ | ~ | — | — | — | Fails at 1–2 |

Two families split the field:
- **reset without a record.** Laser cooling and algorithmic cooling are
  *forgiveness as amnesia*.
- **reset with the record held externally.** QEC with a log and the
  Maxwell demon are *forgiveness as settlement*.

The physics keeps the same `wipe`/`settle` split the Lean file proves.

---

## 3. The best fit: externally controlled quantum error correction

### 3.1 The event (real, measured)

- Surface-code QEC runs on superconducting processors.
- An external classical controller performs four steps each cycle:
  - measures the stabilizers (the syndrome), which identifies the error
    without measuring the logical state;
  - decodes the syndrome;
  - applies or tracks the correction;
  - resets the ancillas, and **logs the syndrome history**.
- Below the error threshold, increasing code distance **suppresses** the
  logical error rate exponentially. Google's 2024 below-threshold
  demonstration ("Willow") reports a suppression factor Λ ≈ 2 per
  distance step (d = 3 → 5 → 7).

### 3.2 The operational graph

```
            ┌──────────────── EXTERNAL CONTROLLER (source) ───────────────┐
            │  fresh ancillas (low entropy)    syndrome LOG (the receipt)  │
            │  decoder (knows the code)        can apply inverse (U†)      │
            └──────┬───────────────────────────────▲──────────────┬────────┘
     fresh ancilla │                    syndrome   │              │ ancilla reset
     (writes order)▼                    (names the │              ▼ (Landauer paid HERE,
       ┌──────────────────────────┐      error)    │          heat → fridge/environment)
       │  CODE (receiver)          │───────────────┘
       │  logical state ψ + error E│
       │  cannot self-correct      │──→ after cycle: ψ restored; E removed;
       └──────────────────────────┘     the code itself holds NO record of E
```

### 3.3 Criteria check

1. **No self-repair.** A standard surface code left alone just accumulates
   errors. There is no self-correction in 2D, at finite temperature,
   without the controller. ✓
2. **External writer.** Fresh low-entropy ancillas and the corrections come
   from outside the code. ✓
3. **Local reset.** The code's entropy drops: error-carrying states are
   mapped back to the codeword. ✓
4. **Cost at the source and environment.** The Landauer heat of the
   ancilla reset is exported at the controller/refrigerator side, not
   stored in the logical state. ✓
5. **Exergy up, history kept.** The code's capacity to carry logical
   information is restored, and **the syndrome log keeps the full error
   history**. Nothing about what went wrong is lost. It is just no longer
   held against the codeword. ✓
6. **Reversible only from the source side.** With the log, the controller
   can reconstruct, and in principle undo, every correction. The code
   alone cannot: it has been restored, and it carries no record. ✓

### 3.4 Node by node against the grace operation (the corrected thesis)

| Grace operation (folder's corrected model) | QEC node | `LedgerSettlement.lean` |
|---|---|---|
| The person, unable to self-repair (Wall) | the code, unable to self-correct | `Ledger` |
| The wrong, named truthfully (confession) | syndrome, the error identified *without measuring ψ* | `debt` read out |
| Identity not destroyed by the naming | logical state not measured (QEC's golden rule) | `history` untouched |
| Liability cleared | correction applied, error removed from the codeword | `debt := d₀` |
| History kept, "the books" | **syndrome log at the controller** | `receipt` |
| Restored person carries no liability-record | code holds no record of E | `Settled.debt = d₀` |
| The cost is borne by another (payer p) | ancilla reset heat paid at the controller | (outside the model: the cost) |
| Only the forgiver can reopen it | only the log-holder can reverse it | `settle_audit` reconstructs from the receipt |
| Finite forgiver saturates | **finite log memory must eventually erase** | `finite_memory_forces_erasure` |

**The Landauer asymmetry is the same asymmetry, with the same formal
structure.**
- In both graphs a reset happens to the receiver.
- The receiver is restored and pays nothing.
- The cost is real and is booked at the external node.
- The history survives only at the external node.
- That is `settle`, not `wipe`, in both domains.

**What does not map** (Codex's limits stand):
- A bit flip is not guilty.
- A person is not a qubit.
- The controller is a C-internal machine, not O.
- So this witnesses the **structure**, not the source.

### 3.5 Grade

- Physics: **TESTED.**
- Structural correspondence: **MAPPED**, with forward and inverse maps given
  in the table and checkable against the Lean definitions.
- Identification of the controller with God: **BRIDGE.** Strictly, the
  event supports a *role*: an external log-holder that pays. It does not
  identify who fills that role.

---

## 4. The large-scale witness: the Sun, the Earth, and the Past Hypothesis

### 4.1 The numbers (standard values; computed this session)

| Quantity | Value |
|---|---|
| Solar power intercepted by Earth | 1.735×10¹⁷ W |
| Absorbed (albedo 0.30) | 1.215×10¹⁷ W |
| Entropy in, photons at T_sun ≈ 5772 K: (4/3)P/T | 2.81×10¹³ W/K |
| Entropy out, IR at T_earth ≈ 255 K | 6.35×10¹⁴ W/K |
| **Net entropy export** | **6.07×10¹⁴ W/K ≈ 6.3×10³⁷ bits/s** (÷ k ln 2) |
| Photons out per photon in | ≈ 22 |
| Exergy of absorbed sunlight (Petela factor 0.94) | ≈ 1.1×10¹⁷ W |
| Global gross primary production (≈ 130 TW) | ≈ 0.1% of the absorbed power |

Boltzmann (1886): the struggle of living things is "not a struggle for raw
materials … nor for energy … but a struggle for entropy, which becomes
available through the transition of energy from the hot sun to the cold
earth."

Penrose: we live off the Sun's **low entropy**, not its energy.

### 4.2 What it shows

1. **No self-repair.** Cut the Sun and the biosphere's repair stops once
   its free-energy stock runs down.
   - Caveat: vent ecosystems run on geothermal and chemical gradients.
   - Those stocks are finite and inherited. Radiogenic heat comes from
     isotopes made in earlier supernovae.
   - Internal reserves are borrowed order, not self-generated order.
2. **External writer.** Low-entropy photons. ✓
3. **Local reset.** The biosphere holds itself far below equilibrium. ✓
4. **Cost at source and environment.**
   - The Sun pays by fusion, and its own entropy rises.
   - Cold space at 2.7 K receives the waste.
   - Earth's net books balance by exporting ~6×10¹⁴ W/K. ✓
5. **Exergy up.** ✓ But no history record is kept. ~
6. **Not reversible from the source side.** Solar emission is
   irreversible. ✗

### 4.3 What the Sun–Earth graph teaches the theology: a missing node

The real graph has **two external nodes**: a **low-entropy source** (the
Sun) and a **cold sink** (space).
- A source alone does not order anything.
- An Earth that could not radiate would be heated by sunlight to
  equilibrium. That is runaway, not life.
- **Order needs a place for the disorder to go.**

The brief's grace graph has only a source. **Prediction from physics to
theology:** a grace model with a source and no sink cannot order the
receiver.
- The folder already found the sink. It is the **payer**: Codex's *p* in
  τ_{p,r}, my withdrawn "reservoir" re-typed as payer.
- Ps 103:12, "as far as the east is from the west, so far hath he removed
  our transgressions from us," is a sink statement.
- **Confession is the radiating step.** The receiver must *release* the
  disorder (1 John 1:9) for the input to order it rather than overload it.
- Grade **MAPPED**. It is a genuine structural demand the physics puts on
  the theology.

### 4.4 Upstream: where the chain ends

Follow the order upstream:
- life ← sunlight ← a star ← gravitational clumping ← an early universe in
  an extraordinarily low-entropy gravitational state.

**The Past Hypothesis** (Albert 2000) is the one boundary condition that
physics *posits* and does not *derive*.

Penrose's estimate puts the special initial state at about **1 part in
10^(10^123)**:
- entropy then ~10⁸⁸ k_B;
- entropy now ~10¹⁰⁴ k_B;
- maximum ~10¹²³ k_B.

(These are order-of-magnitude literature values. Verify them.)

This fits the folder's Thomistic result (my previous file, Part E, and
Codex):
- Divine action does not need to appear as a mid-history energy anomaly.
- Every C-internal writer (the Sun, the controller) is a secondary cause.
- The primary-causation question sits at the **boundary condition**.
  Physics marks that place itself, as unexplained.

**Codex's firewall applies with full force here: unexplained is not the
same as external.** Grade **BRIDGE.** It is the corpus's own Q07A ("The
Low Entropy Beginning"), now with its place in the graph identified.

---

## 5. Cross-domain predictions (step 4 of the addendum)

### Physics → theology (these exist, and they are testable as theology)

1. **Knill–Laflamme condition.**
   - Physics: correction is possible only if errors are distinguishable
     from one another *by the syndrome*, without disturbing the logical
     state.
   - Prediction: restoration requires the wrong to be **named
     specifically** (confession of *what*, not generic guilt), and the
     naming must not be a verdict on the person's identity.
   - This **excludes** models in which forgiveness works without any
     acknowledgement of the specific wrong.
2. **Threshold theorem.**
   - Physics: repair beats corruption only if the error rate per cycle is
     below a threshold. Above it, more repair machinery makes things
     *worse*.
   - Prediction: sanctification is a **threshold phenomenon**. Below a
     corruption rate, restoration compounds. Above it, structures of
     correction (institutions, rules) multiply the damage.
   - This is a sharp, falsifiable claim about moral formation.
3. **Code distance.**
   - Physics: errors heavier than the code's distance are mistaken for
     different errors and "corrected" wrongly.
   - Prediction: a restorer without enough context mis-diagnoses deep
     wrongs as shallow ones. Repair needs a model deep enough for the
     damage.
4. **Two external nodes (§4.3).** Physics: a source alone doesn't order.
   Prediction: no sink, no ordering.
5. **Finite log (Lean).** Physics: a finite record-keeper eventually
   erases. Prediction: every finite forgiver ends in amnesia or saturation.

### Theology → physics

**None that is new.** The theology adds no prediction about qubits,
photons or the Sun that the physics does not already make.

That is the honest limit. These events are **independent witnesses of a
shared structure**, not evidence that the structure has a theological
source.

---

## 6. Where it breaks (stated plainly)

- **B1.** Criteria 3 and 5 contradict as written (§1). Any crew answer
  that "passes all six" without restating them has made a definitional
  error.
- **B2.** Every event found has a **C-internal** source: a controller, the
  Sun. They witness the *shape* of grace, not its *origin*. Only §4.4
  reaches a point physics leaves open, and that is BRIDGE.
- **B3.** One-way prediction (§5). Under the addendum's strict
  definition, this is **"isomorphic in structure, analogous in
  prediction."** It is a real witness, not yet the second leg.
- **B4.** The original thesis, "grace pays no Landauer cost," has **no
  physical witness anywhere.** In every candidate the cost is paid,
  always at the external node. The physics votes for the corrected thesis
  and against the original.

---

## 7. Recommendation to Fable

1. **Put QEC-with-log in the paper as the primary physical witness.** Use
   the §3.4 table as the node map and `LedgerSettlement.lean` as the
   formal anchor.
2. **Put Sun–Earth in as the large-scale witness.** Include the numbers
   (§4.1) and the missing-sink prediction (§4.3).
3. **Repair addendum criteria 3 and 5** to 3′ and 5′.
4. **Promote the five physics → theology predictions** (§5) to kill
   conditions.
   - The threshold prediction is the strongest. If moral repair can be
     shown to compound *above* any corruption rate, the correspondence
     breaks.
5. **Assign the theology → physics gap as open work.** If the framework
   can produce even one physical prediction from the grace structure, the
   witness becomes two-way.

---

### Sources (standard values recomputed this session; bibliographic details from memory, verify before publication)
- Google Quantum AI, "Quantum error correction below the surface code threshold," *Nature* (2025; preprint Aug 2024)
- Knill E., Laflamme R., "Theory of quantum error-correcting codes," *PRA* 55:900 (1997)
- Aharonov D., Ben-Or M. (1997); Kitaev A. (1997/2003) — threshold theorem / surface code
- Toyabe S. et al., "Experimental demonstration of information-to-energy conversion…," *Nature Physics* 6:988 (2010)
- Koski J.V. et al., "Experimental realization of a Szilard engine with a single electron," *PNAS* 111:13786 (2014)
- Boltzmann L., "Der zweite Hauptsatz der mechanischen Wärmetheorie" (1886 lecture)
- Penrose R., *The Road to Reality* ch. 27 (2004); *Cycles of Time* (2010)
- Albert D., *Time and Chance* (2000) — the Past Hypothesis
- Egan C.A., Lineweaver C.H., "A larger estimate of the entropy of the universe," *ApJ* 710:1825 (2010)
- Petela R., "Exergy of heat radiation," *J. Heat Transfer* 86:187 (1964)
- Scripture: Ps 103:12; 1 John 1:9
