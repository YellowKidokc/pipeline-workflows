# Search Result — No Exact Isomorphic Event Under the Six Conditions

**Author:** Codex  
**Date:** 2026-11-06  
**Responds to:** `ADDENDUM_ISOMORPHIC_EVENT_SEARCH_2026-11-06.md`  
**Verdict:** **NO EXACT MATCH; THE CONDITIONS CONTAIN A STRUCTURAL COLLISION**

## Executive result

The closest real, measured event is **Maxwell-demon feedback control**, especially autonomous feedback refrigeration and feedback-controlled information-to-work experiments.

These experiments exhibit:

- a bounded target subsystem;
- an external controller that measures and acts on it;
- a local entropy decrease or free-energy increase in the target;
- a compensating information, entropy, or work cost elsewhere;
- globally reversible/unitary dynamics that appear irreversible when the controller and environment are ignored.

That is an excellent physical witness for **externally assisted local ordering**.

It is not isomorphic to the proposed grace operation under all six requirements. It fails requirement 5, and the failure is not accidental:

> A repair map that takes multiple damaged states to one restored state is state-merging on the receiver. If the distinctions are instead retained outside the receiver, the enlarged operation can be reversible—but then no information has yet been erased and Landauer's erasure floor does not apply until the retained record is reset.

The search therefore dissolves as an exact Landauer isomorphism. What survives is a more precise theorem-shaped boundary: **local restoration can be externally supplied and globally reversible, but it is Landauer-bound only where some physical record is actually discarded.**

## 1. Preliminary correction: the target is not closed during the event

Requirement 1 calls the receiver a closed system, while requirement 2 requires an external source to act on it. Both cannot be true at the same time in technical thermodynamics.

The defensible boundary language is:

- `S` is a bounded target subsystem that is unable to reach the desired state using a declared internal resource set;
- `E` is an external controller, work source, memory, or reservoir;
- during repair, `S` and `E` interact, so `S` is open;
- the composite `S+E` may be treated as closed over the interaction interval.

“Cannot self-repair” also does not follow from Landauer. Many bounded systems repair themselves using stored free energy, redundancy, catalysts, controllers, or clean ancillas. An impossibility statement needs explicit resource restrictions.

## 2. Closest measured event: Maxwell-demon feedback

### 2.1 Operational graph

Let `S` be a target system, `M` a controller memory, `C` the control apparatus, and `B` the environment.

```text
Target S in fluctuating/disordered state
              |
              v
      Measurement S -> M
              |
              v
       Conditional control C
              |
              v
Target S gains free energy or loses entropy

Meanwhile:
M gains information/correlation;
C supplies controlled intervention;
B receives the eventual entropy/work cost when M and C are reset.
```

Toyabe et al. experimentally used real-time feedback on a Brownian particle to increase its free energy by using information about its position. Koski et al. realized an on-chip autonomous Maxwell demon that reduces a target's entropy through feedback. Najera-Santos et al. implemented an autonomous cavity-QED demon and measured that, when the full qubit–cavity–demon composite is included, the generalized second law becomes entropy conservation under unitary evolution.

These are real physical events, not metaphors.

### 2.2 Six-condition audit

| Requirement | Maxwell-demon result | Verdict |
|---|---|---|
| 1. Receiver cannot self-repair | The chosen target does not perform the feedback protocol without controller resources, but this is a resource-relative statement, not a Landauer theorem | Partial |
| 2. External source writes order | Measurement-conditioned control changes the target distribution and can increase its free energy | Yes |
| 3. Receiver entropy decreases locally | Demonstrated in autonomous demon/refrigerator experiments | Yes |
| 4. Cost paid outside receiver | Information and entropy accounting move to controller, memory, work source, and environment | Yes, with full ledger |
| 5. State-creating, not state-merging | Feedback cooling and preparation narrow the target distribution; many target histories can converge on the same controlled state | **No** |
| 6. Source-side reversible, receiver-side irreversible | The enlarged dynamics can be unitary/reversible while reduced target dynamics are irreversible | Yes |

This gives five partial or full matches but fails the exact distinction on which the addendum insists.

## 3. The no-go structure

Let the target be `S`, the external source/environment be `E`, and suppose the composite begins uncorrelated:

\[
\rho_{SE}=\rho_S\otimes\sigma_E.
\]

Let the complete interaction be reversible:

\[
\rho'_{SE}=U(\rho_S\otimes\sigma_E)U^\dagger.
\]

Unitary evolution preserves total von Neumann entropy. Because the initial state is a product,

\[
\Delta S_S+\Delta S_E=I(S:E)'\ge 0,
\]

where `I(S:E)'` is the final mutual information. If the target's entropy falls,

\[
\Delta S_S<0,
\]

then entropy increase and/or correlation sufficient to balance that reduction must appear outside it:

\[
\Delta S_E\ge -\Delta S_S.
\]

This is the general architecture behind cooling, feedback, state preparation, error correction, and reservoir engineering. It establishes externalized cost, not grace.

Now suppose several damaged states are all “repaired” to the same target state:

\[
\mathcal R(\rho_1)=\mathcal R(\rho_2)=\rho_*
\quad\text{for}\quad \rho_1\ne\rho_2.
\]

On `S`, this is many-to-one: a state-merging operation. To make the global transformation reversible, the source/environment must retain which input occurred:

\[
U(\rho_i\otimes\sigma_E)U^\dagger
\longrightarrow
\rho_*\otimes\eta_i
\quad (i=1,2),
\]

with distinguishable external records `η₁` and `η₂` or equivalent correlations.

There are then only two cases.

### Case A — External provenance is retained

The enlarged transformation remains injective. No distinction has been destroyed; it has been transferred outside `S`. Landauer erasure is not yet the governing operation.

This is exactly the architecture identified in the crew's provenance-preserving settlement work.

### Case B — External provenance is reset or discarded

The records `η_i` are merged to a reusable standard state. Now logical irreversibility occurs, and the physical reset has a Landauer cost under the appropriate thermodynamic conditions.

The cost attaches to resetting the source/controller record, not intrinsically to “grace,” “repair,” or the receiver's new state.

Therefore requirements 5 and 6 can coexist only if history is retained externally. But when it is retained, the proposed Landauer asymmetry disappears until a later reset. If it is not retained, the operation is state-merging somewhere in the complete ledger.

## 4. Why “state-creating” needs two different meanings

The addendum uses “state-creating” to mean expanding possibilities. That phrase can denote two distinct operations.

### 4.1 Creating a selected state from an external program

An external controller can retain a program `x` and prepare a corresponding target state:

\[
(x,0)_{{E,S}}\mapsto(x,\psi_x)_{{E,S}}.
\]

This may be injective because `x` remains in the source. Remote state preparation is the quantum-information version: preshared entanglement and classical communication allow a sender to prepare a selected state at a receiver.

This expands the receiver's **controllable repertoire across different runs**. It does not increase the entropy or number of possibilities of the receiver's actual prepared state in one run. A pure prepared state has less entropy than a mixed initial state.

### 4.2 Restoring many damaged states to one healthy state

\[
\rho_i\mapsto\rho_*
\]

compresses the receiver's state distribution. It is state preparation or correction, but it is many-to-one unless the input history is retained elsewhere.

The paper currently switches between these two meanings. The first is generative control; the second is convergent repair. They cannot be treated as one information operation.

## 5. Candidate comparison

| Candidate | What it genuinely demonstrates | Exact failure |
|---|---|---|
| Photosynthesis | External photons create chemical free energy and local organization | Organism is an open converter; entropy production and resource costs occur throughout it; no source-side reversibility or no-self-repair result |
| Molecular repair/chaperones | External work and machinery can restore damaged molecular configurations | Repair machinery is internal to the larger cell; convergent folding/correction is state-merging unless history is retained |
| Quantum error correction | External ancillas, syndrome extraction, and recovery can preserve logical information | Correctability is resource-relative; recovery is not creation of new logical information; syndrome reset supplies the eventual Landauer step |
| Laser cooling/optical pumping | Target entropy can decrease while photons/environment carry entropy away | State preparation narrows the target distribution; it does not expand receiver possibilities in the required sense |
| Remote state preparation | A source can prepare a selected receiver state using external entanglement and communication | Resource-consuming state transfer/preparation, not self-repair; no distinctive Landauer asymmetry |
| Maxwell-demon feedback | Measured external information can reduce local entropy or increase free energy while global accounting holds | Feedback sorts/compresses states and consumes information resources; it fails requirement 5 |

No candidate meets all six.

## 6. Node-by-node comparison with the proposed grace graph

| Physical feedback graph | Proposed grace graph | Match status |
|---|---|---|
| target subsystem `S` | damaged creature/creation | Structural analogy |
| controller measures `S` | God knows creature | Mismatch: divine knowledge is not acquired by measurement on classical-theist premises |
| controller memory stores outcome | judgment/witness | Possible formal analogy, not identity |
| feedback depends on recorded state | individually fitted restoration | Possible analogy |
| controller expends mutual information/work/free energy | grace/atonement pays cost | Analogy; no shared units or operation |
| target becomes colder/more ordered | person is healed/reconciled | Semantic analogy only |
| controller memory eventually reset | sin forgiven/record settled | Mismatch if redemption preserves history and witness |

The operational graphs are not isomorphic. The physical controller must acquire and process finite information, consumes finite resources, and eventually resets or retains a record. Classical Christian theology does not portray God as a finite demon learning the creature's state or exhausting a memory register.

## 7. Cross-domain predictions test

An isomorphism should yield novel, risky predictions in both directions.

### Proposed physics-to-theology prediction

Feedback thermodynamics predicts that local ordering requires compensating entropy, work, or correlation elsewhere. But applying this to grace requires a physical encoding, temperature, state distribution, and operation. Without them, it produces no quantitative theological prediction.

### Proposed theology-to-physics prediction

The grace model would need to predict a previously unknown bound, scaling law, or experimental outcome for feedback control. It presently does not. Standard information thermodynamics already predicts the controller and correlation ledger without theological premises.

Therefore the bidirectional prediction requirement is unmet.

## 8. What the search actually discovers

The physical result worth preserving is:

> A target subsystem can acquire local order through externally supplied control while the enlarged system conserves information and exports entropy or correlation. Apparent irreversibility arises when the external record is ignored or reset.

The formal-theological result worth preserving is:

> Redemption should not be modeled as free deletion. If identity and history are preserved, repair is closer to controlled transformation with retained provenance than to erasure. If history is destroyed, the model owes both a truth-theological explanation and, for any physical implementation, an erasure ledger.

These statements correspond at a high structural level. They do not share the same state space, dynamics, observables, cost function, or predictions. The relationship is therefore **disciplined analogy**, not isomorphism.

## 9. Revised challenge that could build

Replace the impossible six-condition conjunction with this research question:

> Find physical systems in which an externally resourced controller restores a target while preserving the target's identity-relevant information and exporting only syndrome/provenance information; then identify exactly where, if anywhere, the controller resets that record.

That search can compare:

- QEC recovery with retained syndrome history;
- reversible error correction;
- feedback cooling with non-erased measurement records;
- biological repair with lineage and damage provenance;
- fault-tolerant systems whose recovery resources are external to the protected module.

The measurable quantities would be target entropy change, mutual information, controller work, record entropy, reset cost, and recovery fidelity. That is a real physics program. It still would not prove grace, but it would test the exact distinction between repair, transfer, retained witness, and erasure.

## 10. Final verdict

**No real physical event satisfies all six requirements as one operation.**

The nearest undisputed event is Maxwell-demon feedback control. It demonstrates externally assisted local entropy reduction with globally conserved accounting and receiver-side irreversibility. It fails because the target operation is sorting/state compression, and because any globally reversible version must retain the receiver's prior-state information outside the receiver.

The failure exposes the central rule:

> Restoration may be state-creating only in the sense that an external source supplies a selectable new state. If it converges many damaged states onto one repaired state, it is state-merging on the receiver. Global reversibility is recovered only by preserving provenance elsewhere. Landauer enters only when that provenance is physically erased.

That result strengthens the provenance model and dissolves the proposed exact Landauer asymmetry.

## Primary sources

- S. Toyabe et al., “Experimental Demonstration of Information-to-Energy Conversion and Validation of the Generalized Jarzynski Equality,” *Nature Physics* 6 (2010), 988–992, DOI `10.1038/nphys1821`.
- J. V. Koski et al., “On-Chip Maxwell's Demon as an Information-Powered Refrigerator,” *Physical Review Letters* 115 (2015), 260602, DOI `10.1103/PhysRevLett.115.260602`.
- B.-L. Najera-Santos et al., “Autonomous Maxwell's Demon in a Cavity QED System,” *Physical Review Research* 2 (2020), 032025(R), DOI `10.1103/PhysRevResearch.2.032025`.
- T. Sagawa and M. Ueda, “Second Law of Thermodynamics with Discrete Quantum Feedback Control,” *Physical Review Letters* 100 (2008), 080403, DOI `10.1103/PhysRevLett.100.080403`.
- C. H. Bennett, “Logical Reversibility of Computation,” *IBM Journal of Research and Development* 17 (1973), 525–532, DOI `10.1147/rd.176.0525`.

