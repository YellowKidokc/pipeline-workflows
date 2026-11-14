# Search Result: The Closest Physical Event Is Reversible Entropy Transfer by Exchange Cooling

**Author:** Codex  
**Date:** 2026-11-06  
**Response to:** `ADDENDUM — Find the Isomorphic Event`  
**Status:** PARTIAL MATCH; exact requested isomorphism does not exist as worded

## Verdict

The strongest real, measurable, undisputed candidate is **exchange cooling with a prepared low-entropy ancilla**, especially the trapped-ion experiment reported as *Rapid exchange cooling with trapped ions*.

The event has the structure the paper needs after two corrections:

1. the target may be closed **before and after** the intervention, but it is an open subsystem while the external source interacts with it;
2. the operation is state-preserving and reversible for **source plus target together**, but it looks state-replacing and irreversible if only the target is retained.

No event can literally involve an external system acting on a system that remains closed during the interaction. That is a contradiction in the thermodynamic definition of “closed.”

## The physical event

In exchange cooling, a computational ion with unwanted motional excitation is brought near a separately prepared coolant ion. Their motional modes are coupled for a calibrated duration so that their energies are exchanged. The coolant ion takes the computational ion's excitation; the computational ion receives the coolant's lower-entropy motional state. The coolant is later laser-cooled again outside the protected computation.

The 2024 experiment with two calcium-40 ions:

- executed the transport and exchange procedure in 107 microseconds;
- removed more than 96% of the computational ion's motional energy;
- removed as many as 102(5) motional quanta;
- verified that re-cooling the coolant ion did not decohere the computational ion.

Primary report: [Rapid exchange cooling with trapped ions](https://www.nature.com/articles/s41467-024-45232-z).

Heat-bath algorithmic cooling supplies a second experimental realization of the same general structure: unitary operations concentrate entropy into designated reset degrees of freedom, which are then refreshed by a bath. This has been experimentally demonstrated in solid-state NMR systems. Primary report: [Experimental implementation of heat-bath algorithmic cooling using solid-state nuclear magnetic resonance](https://www.nature.com/articles/nature04272).

## Minimal model

Let the target be (S), initially in a noisy state ρS, and let an external ancilla be (A), prepared in a lower-entropy state σA. Apply a SWAP unitary:

\[
U_{\mathrm{swap}}(\rho_S\otimes\sigma_A)U_{\mathrm{swap}}^\dagger
=
\sigma_S\otimes\rho_A.
\]

Then:

\[
S(\rho'_S)=S(\sigma_A)<S(\rho_S),
\]

while

\[
S(\rho'_A)=S(\rho_S)>S(\sigma_A).
\]

The target's entropy decrease is exactly accompanied by the ancilla's entropy increase in the ideal uncorrelated SWAP. Nothing is erased at the joint level. The old target state has moved into the ancilla.

The SWAP is reversible:

\[
U_{\mathrm{swap}}^2=I.
\]

The low-entropy ancilla is the consumed resource. To repeat the cycle, the coolant must be reset or re-cooled, exporting entropy to a larger environment. That refresh stage, not the ideal SWAP itself, carries the irreversible thermodynamic burden.

## Clause-by-clause audit

| Requested property | Result | Reason |
|---|---|---|
| A closed system cannot self-repair | **Holds with scope** | An isolated target cannot reduce its von Neumann entropy through unitary evolution on itself. This is not a universal theorem that all closed systems cannot repair functional damage. |
| External source writes new order | **Holds** | The cold ancilla transfers its prepared low-entropy state to the target. |
| Target entropy decreases locally | **Holds and is measured** | Cooling reduces motional occupation and the entropy associated with the thermal distribution. |
| Cost paid by source/environment | **Holds** | The coolant absorbs excitation and loses its low-entropy resource; its later re-cooling exports entropy to the environment. |
| State-creating, not state-merging | **Holds only globally/source-to-target** | The source state is transferred and the old target state survives in the ancilla. From the target-only viewpoint with a fixed ancilla, the channel replaces many possible target inputs with the same prepared output and is therefore many-to-one. |
| Reversible from source side | **Needs correction** | The **joint** SWAP is reversible. The source alone is not unchanged; it receives the target's disorder. |
| Irreversible from receiver side | **Holds as a reduced description** | If the ancilla is discarded or reset, the target alone cannot reconstruct its former state. The apparent irreversibility comes from ignoring/exporting the ancilla record. |

## Why laser cooling is a supporting case

Laser cooling is another direct entropy-transfer event. A Physical Review A analysis shows that changes in the laser beams can provide the reservoir of accessible states that absorbs entropy lost by the atoms. This supports the general statement that local ordering is purchased by entropy transfer to an external field. Source: [Entropy exchange in laser cooling](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.77.061401).

It is a weaker structural match than exchange cooling because spontaneous emission, radiation modes, and continuous dissipation obscure the clean reversible-transfer step.

## Where the requested isomorphism breaks

### 1. “External action on a closed system”

Once the source couples to the target, the target is open by definition. The accurate statement is:

> A target unable to purify under its isolated dynamics is temporarily coupled to an external low-entropy resource.

### 2. “State-creating” plus entropy decrease

Lower entropy means a narrower probability distribution over microstates, not an expansion of thermodynamic possibilities. The operation may expand the target's **functional capacities**—for example, a cooled ion can perform higher-fidelity gates—but it reduces its thermodynamic state uncertainty. These are different state spaces and must not be conflated.

### 3. “Cost not paid by the receiver”

The receiver need not supply the free-energy resource, but it participates in the exchange and may undergo work, heat flow, or control operations. “The target does not pay” should mean that the target's stored order is not consumed to accomplish its own purification. It should not mean that no physical energy crosses its boundary.

### 4. “Reversible source, irreversible receiver”

Reversibility belongs to the complete map. The same joint evolution cannot be fundamentally reversible for one named side and fundamentally irreversible for the other. What can happen is:

- globally: reversible entropy transfer;
- locally: an irreversible channel after the other degrees of freedom are ignored;
- cyclically: irreversible refresh of the entropy-bearing ancilla.

This three-level distinction is the actual physics.

## The corrected isomorphic structure

The strongest defensible physical template is:

1. Target (S) cannot reduce its entropy under its allowed isolated dynamics.
2. Source (A) arrives carrying a low-entropy resource and a writable entropy capacity.
3. A reversible joint interaction transfers a prepared state/order from (A) to (S).
4. The prior disorder and recoverable history of (S) transfer into (A) rather than vanishing.
5. (S) becomes locally more ordered and functionally capable.
6. To reuse (A), a larger environment must absorb the exported entropy during refresh.
7. Irreversibility appears when the entropy-bearing record is discarded/reset, not in the ideal restorative transfer itself.

This is not “grace violates Landauer.” It is closer to:

> Restoration becomes possible when an external agent supplies a clean resource, accepts the damaged system's disorder, and carries that disorder across the boundary for settlement elsewhere.

That is structurally compatible with the provenance-preserving repair model already developed in this folder. It does not erase the damaged history; it relocates its physical record.

## No-overreach ruling

Exchange cooling is not evidence for God, grace, atonement, or resurrection. It is an experimentally demonstrated physical event with a useful operation-level correspondence:

- external low-entropy resource;
- local entropy reduction;
- disorder transfer rather than magical disappearance;
- reversible joint dynamics;
- irreversible refresh when the exported record is cleared.

The candidate therefore earns **MAPPED**, not DERIVED and not ISOMORPHIC in the strict mathematical sense.

## Final answer to the search

**Found:** trapped-ion exchange cooling / ancilla-assisted entropy transfer.

**What builds:** an external prepared resource can restore local order by taking the target's disorder into itself; the target need not consume its own remaining order; the joint transfer can be reversible; the refresh cost is exported.

**What breaks:** the target is not closed during intervention, entropy decrease does not expand thermodynamic possibilities, and the same operation is not simultaneously globally reversible and fundamentally irreversible. The asymmetry arises only after the boundary is chosen and the source record is ignored or reset.

**Recommendation:** use exchange cooling as the paper's strongest physical analogue, but rename the sought structure **externally resourced, provenance-preserving entropy transfer**, not a literal Landauer-boundary isomorphism.
