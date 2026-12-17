# Theophysics domain-vault beef-up inventory

Date: 2026-11-19  
Status: Working acquisition list; no scraping or vault mutation performed  
Benchmark: `\\192.168.2.50\h_hp\Obsidian\TH_ Conscious theory`

## Purpose

Build each domain vault into a source-anchored research surface comparable to the consciousness vault: navigable categories, domain dashboards, primary and authoritative sources, explicit Theophysics contact points, objections, and honest gaps.

This is an acquisition plan, not a declaration that a source supports the framework. Every acquired source should retain its URL, author or institution, publication date, access date, source type, and the exact claim it is being used to evaluate.

## Current baseline

| Vault | Markdown files | Immediate reading |
|---|---:|---|
| TH_Biophysics | 3 | Critically thin; presently centered on DNA methylation |
| TH_Complex_Systems | 15 | Useful seed set; needs authoritative coverage of emergence, networks, criticality, and attractors |
| TH_Cross_Domain | 10 | Several generated mappings; needs explicit bridge-method and counterexample material |
| TH_Historical_Docs | 21 | Small documentary collection; scope and provenance need clarification |
| TH_Information_Theory | 37 | Stronger seed; needs better separation of Shannon, algorithmic, semantic, quantum, and thermodynamic information |
| TH_Mathematics | 11 | Critically thin relative to the framework's formal claims |
| TH_Neuroscience_Moral | 1 | Critically thin; one Greene/fMRI entry cannot carry moral neuroscience |
| TH_Philosophy | 391 | Large, but should be mapped and quality-audited rather than merely enlarged |
| TH_Philosophy_Science | 14 | Thin for the methodological burden placed on it |
| TH_Physics | 350 | Large; prioritize gap analysis, source quality, and bridge-specific anchors rather than bulk growth |
| TH_Scripture | 28 | Broad religious folders but little visible Christian biblical scholarship at root |
| TH_Theology | 14 | Critically thin for Trinity, grace, atonement, resurrection, divine attributes, and salvation claims |
| TH_Uncategorized | 19 | Contains obvious relocation candidates and raw HTML-heavy captures; triage before adding material |

The consciousness benchmark currently has 71 Markdown files across 11 theory families, with a root MOC, domain dashboards, overview notes, remaining-theory notes, contact ratings, known failure points, and pending phases. That structure is worth reusing, but its claims still require source-level verification.

## Acquisition standard for every vault

Each domain should eventually contain:

1. `_MOC.md` — scope, folder map, coverage table, current gaps, and navigation.
2. `DOMAIN_DASHBOARD.md` per major subdomain — what the field says, strongest sources, competing schools, and framework contact.
3. `SOURCES/PRIMARY` — original papers, books, datasets, standards, experiments, or historical documents where legally accessible.
4. `SOURCES/REVIEWS` — systematic reviews, major surveys, handbooks, and authoritative reference entries.
5. `THEOPHYSICS_CONTACT.md` — claim-by-claim contact, with separate columns for evidence, model result, bridge interpretation, and theological identification.
6. `OBJECTIONS_AND_ALTERNATIVES.md` — strongest live alternatives and counterexamples.
7. `ACQUISITION_LOG.md` — URL, source type, date, hash, extraction method, and destination.
8. `OPEN_GAPS.md` — missing sources and unresolved questions; absence must not be silently treated as support.

## Preferred source systems by vault

These are the default discovery and authority layers. They do not imply that every item returned by a database is reliable or relevant; individual sources still require claim-level review.

| Vault | Preferred source systems |
|---|---|
| TH_Philosophy | Stanford Encyclopedia of Philosophy (SEP), Internet Encyclopedia of Philosophy (IEP), PhilPapers |
| TH_Philosophy_Science | SEP, PhilSci-Archive, *British Journal for the Philosophy of Science*, *Philosophy of Science* |
| TH_Physics | arXiv, INSPIRE-HEP, NIST CODATA, Particle Data Group, *Living Reviews in Relativity* |
| TH_Mathematics | nLab, Encyclopedia of Mathematics, Mathlib documentation, zbMATH Open, OEIS |
| TH_Information_Theory | Shannon (1948), Cover and Thomas, Landauer (1961), Bennett (1982), arXiv cs.IT |
| TH_Neuroscience_Moral | PubMed, PubMed Central, bioRxiv, PsyArXiv, OSF preregistrations |
| TH_Biophysics | PubMed Central, bioRxiv, Protein Data Bank, *Biophysical Journal* |
| TH_Complex_Systems | Santa Fe Institute working papers, arXiv nlin, arXiv physics.soc-ph, Complexity Explorer |
| TH_Theology | New Advent, Christian Classics Ethereal Library, St Andrews Encyclopaedia of Theology, ATLA |
| TH_Scripture | STEP Bible, Blue Letter Bible, Sefaria, NET Bible notes, Perseus Greek texts |
| TH_Historical_Docs | Internet Archive, Perseus, Early Church Texts, Newton Project, Einstein Papers Project, Darwin Online |
| TH_Cross_Domain | *Zygon*, *Theology and Science*, Faraday Institute, Templeton-funded outputs, PEAR and Global Consciousness Project publications plus their strongest critiques |
| TH_Uncategorized | No new acquisition; sort and relocate reviewably |

Cross-cutting discovery and checking: OpenAlex and Crossref for metadata, Unpaywall for legal open copies, and the Retraction Watch database before a source is promoted into a claim packet.

## Durable-link and source-record policy

- Papers: store the DOI as `https://doi.org/...`.
- Preprints: store the arXiv identifier with its version, because versions can materially differ.
- SEP: store the archived seasonal edition used, not only the mutable live entry.
- Wikipedia: store the permanent revision link; use it for orientation, then cite primary or authoritative sources for evidence.
- Medical and biological literature: store PMID and PMCID when available.
- Scripture: store `Book.chapter.verse` plus the translation or textual edition.
- Other web sources: keep the live URL and a Wayback snapshot together.
- Copyrighted works: retain identifiers, bibliographic metadata, an original summary, and only the short passage needed for evaluation; do not publish full copyrighted text.

Each source should have exactly one canonical record, assigned an ID such as `SRC-0001`. Claims reference source IDs rather than duplicating bibliographic data. Minimum record:

```json
{
  "source_id": "SRC-0001",
  "source_type": "journal-article",
  "title": "",
  "authors": [],
  "publication_date": "",
  "permanent_id": { "kind": "doi", "value": "" },
  "permanent_url": "",
  "archived_url": "",
  "accessed_date": "YYYY-MM-DD",
  "legal_access_url": "",
  "retraction_status_checked": false,
  "summary": "",
  "passages": [
    { "quote": "", "locator": "page or section", "supports": [] }
  ],
  "content_hash": "",
  "provenance_notes": ""
}
```

The source record is evidence inventory, not an endorsement. Every claim-to-source edge should say whether the source supports, qualifies, conflicts with, or merely contextualizes the claim.

## Existing acquisition tooling located

An older `Theory_Downloader` was located inside the AXIOM intake comparison snapshot under `SOURCE_SNAPSHOT/CDC - Cross Domain Coherence/_Incoming_Sorting/Programs_Import/Theory_Downloader`. It includes PDF downloaders, conversion scripts, Excel manifests, retry/state files, and a substantial prior download set. Treat it as an archival candidate until a canonical working copy is identified; do not run it in place or write new output into the snapshot.

The active `Research-Acquisition` repository also contains a generic Crawl4AI batch downloader and a paper workbench that preserves source URLs, hashes, and exact evidence spans. The old downloader should be evaluated for reusable acquisition logic, while the workbench should remain the stronger provenance and claim-extraction layer.

## Domain acquisition list

### TH_Mathematics — first priority

Needed anchors:

- Formal logic: soundness, completeness, consistency, model theory, proof theory, and the limits of formal systems.
- Gödel: original statements plus careful modern expositions that prevent illegitimate transfer from arithmetic to minds, morality, or theology.
- Tarski: scope of undefinability results and limits on the “Truth beneath the system” move.
- Type theory and category theory: objects, morphisms, operations, higher-order structure, and whether the “plus sign” argument is formally warranted.
- Symmetry mathematics: Lie groups/algebras, Noether prerequisites, representation theory, gauge symmetry, symplectic geometry, Darboux theorem, Casimir invariants.
- Dynamical systems: fixed points, attractors, bifurcations, stability, phase transitions, and control theory.
- Statistics: Monte Carlo null construction, multiple comparisons, preregistration, effect sizes, Bayesian model comparison, and sensitivity analysis.
- Formal verification: what Lean proves, what encoded definitions assume, proof-kernel trust, and model-to-world validation.

Immediate deliverable: a dashboard that maps every mathematical term used by the Master Equation to a standard definition, a source, the framework usage, and any usage drift.

### TH_Theology — first priority

Needed anchors:

- Trinity: Nicene and Cappadocian sources; Augustine and Aquinas; contemporary analytic theology; major non-Trinitarian objections.
- Divine simplicity, aseity, love, righteousness, justice, mercy, immutability, and freedom.
- Creation and providence: primary/secondary causation, regularity, miracle, and divine action.
- Grace and salvation across Augustinian, Thomist, Reformed, Arminian, Wesleyan, Catholic, Orthodox, and participatory accounts.
- Atonement: substitution, Christus Victor, satisfaction, recapitulation, moral influence, restorative and governmental theories.
- Resurrection: doctrinal meaning separated from historical argument and from formal conditional results.
- Evil, privation, fall, demonic agency, freedom, and divine hiddenness.
- Christology: Incarnation, two natures, representation, impeccability, death, and resurrection.

Immediate deliverable: a doctrine matrix showing where the framework agrees with, extends, or conflicts with established Christian traditions.

### TH_Information_Theory — first priority

Needed anchors:

- Shannon's original channel theory and explicit warnings about semantic overextension.
- Algorithmic information: Kolmogorov complexity, Solomonoff induction, Chaitin incompleteness.
- Semantic information and misinformation: Floridi, Bar-Hillel/Carnap, truth-linked approaches, and critiques.
- Landauer principle: original result, modern experimental tests, and the distinction between logical irreversibility and measurement.
- Quantum information: unitarity, no-cloning, decoherence, measurement, black-hole information, and conservation claims.
- Information ontology: Wheeler, physical information, structural realism, digital physics, and objections.
- Biological information: causal, teleonomic, and semantic accounts; avoid treating all correlations as messages.

Immediate deliverable: an “information is conserved” claim audit distinguishing classical, quantum, thermodynamic, semantic, and theological meanings.

### TH_Philosophy_Science — first priority

Needed anchors:

- Demarcation and scientific explanation: Popper, Kuhn, Lakatos, Feyerabend, Hempel, van Fraassen, inference to the best explanation.
- Model realism and idealization: what equations represent and when cross-domain reuse is explanatory versus metaphorical.
- Underdetermination, theory-ladenness, auxiliary hypotheses, and Bayesian confirmation.
- Mechanistic explanation versus unification, structural realism, and emergence/reduction.
- Falsifiability, risky prediction, preregistration, and post hoc pattern discovery.
- Philosophy of physics boundaries for entropy, measurement, symmetry, conservation, and information.

Immediate deliverable: a bridge-validation rubric for every physics-to-theology mapping.

### TH_Neuroscience_Moral — first priority

Needed anchors:

- Dual-process moral judgment and the current status of Greene-style trolley findings.
- Lesion, stimulation, developmental, cross-cultural, and replication evidence.
- Moral emotion: empathy, guilt, shame, disgust, compassion, and psychopathy.
- Agency, volition, inhibition, prediction, readiness potentials, and critiques of Libet-style interpretations.
- Social cognition, theory of mind, norm learning, reinforcement, and value construction.
- Neural synchrony/coherence claims, with safeguards against equating measured synchrony with moral or phenomenal coherence.
- Meta-analyses and negative results, not only landmark studies.

Immediate deliverable: a claim table separating neural correlate, causal intervention, behavioral interpretation, moral conclusion, and theological interpretation.

### TH_Biophysics — second priority

Needed anchors:

- Non-equilibrium thermodynamics of living systems.
- Molecular information, transcription, epigenetics, repair, error correction, and signaling.
- Self-organization, autocatalysis, metabolism, homeostasis, and autopoiesis.
- Bioelectric patterning, morphogenesis, developmental constraints, and regeneration.
- Free-energy and active-inference approaches, with critiques.
- Origin-of-life transitions and the difference between chemistry, function, and meaning.
- Biological robustness, degeneracy, redundancy, and multi-scale causation.

Immediate deliverable: expand beyond the single DNA-methylation anchor and create a mechanism/evidence/interpretation matrix.

### TH_Complex_Systems — second priority

Needed anchors:

- Network theory, small-world and scale-free claims, controllability, modularity, and robustness.
- Self-organized criticality and its empirical limits.
- Attractors, bifurcations, chaos, synchronization, Kuramoto dynamics, and metastability.
- Emergence, downward causation, multi-scale models, and universality.
- Agent-based modeling, path dependence, tipping points, and resilience.
- Goodhart's law, measurement feedback, and model failure.

Immediate deliverable: identify which structures are genuinely universal and which are only recurring modeling choices.

### TH_Cross_Domain — second priority

Needed anchors:

- Formal criteria for analogy, homology, isomorphism, equivalence, shared equation form, and metaphor.
- Transfer-learning and model-reuse literature: when structure transfers and when semantics do not.
- Counterexamples where identical equations describe ontologically unrelated systems.
- Dimensional analysis, parameter interpretation, invariants, boundary conditions, and predictive transfer.
- A registry of every Theophysics bridge with source domain, target domain, preserved structure, added premises, and kill condition.

Immediate deliverable: the central cross-domain bridge ledger. This is one of the most important credibility documents in the whole project.

### TH_Physics — targeted gap work, not bulk acquisition

Needed anchors:

- Quantum measurement interpretations: decoherence, Everett, Bohm, objective collapse, QBism, relational QM, consistent histories.
- Noether theorem prerequisites and limitations, including open/dissipative/contact systems.
- Thermodynamic entropy and open systems; distinguish local order from entropy decrease.
- General relativity, stress-energy, information-energy claims, and proposed information tensors.
- Gauge theory, SU(3), confinement, and why mathematical resemblance does not by itself establish Trinitarian identity.
- Weak interactions, parity violation, irreversibility, and the exact origin and scope of borrowed decay equations.
- Quantum field theory, vacuum, field ontology, and source terms.
- Consciousness-related quantum claims and null/negative evidence.

Immediate deliverable: a hostile-review source packet for the ten physical-law mappings.

### TH_Philosophy — map and audit before expanding

Needed work:

- Generate a reliable MOC for the existing 391 Markdown files.
- Deduplicate and distinguish full source captures, summaries, generated analyses, and framework interpretations.
- Map philosophy of mind, metaphysics, moral realism, epistemology, philosophy of religion, personal identity, free will, and universals.
- Identify missing primary or standard reference works only after coverage analysis.
- Preserve serious competing positions rather than filing them merely as defeated worldviews.

Immediate deliverable: coverage and provenance audit, not additional volume.

### TH_Scripture — scope repair and source anchoring

Needed anchors:

- Clarify whether this vault means Christian Scripture, comparative scripture, or both.
- Biblical languages and textual criticism for load-bearing terms: Logos, grace, faith, righteousness, justice, mercy, spirit, truth, image, resurrection.
- Historical context and major exegetical alternatives for passages used by the framework.
- Canon formation and manuscript evidence.
- Jewish readings of Hebrew Bible passages later used Christologically.
- Comparative religious texts should remain distinct from claims about Christian Scripture.

Immediate deliverable: passage-to-claim ledger with text, translation, context, interpretive alternatives, and framework use.

### TH_Historical_Docs — define the evidentiary job

Needed anchors:

- Separate primary documents from later commentary and generated summaries.
- For Christianity: early creeds, patristic witnesses, non-Christian references, manuscript history, resurrection-related historical sources, and major skeptical treatments.
- For civilizational or American claims: legislation, court decisions, official statistics, speeches, archival records, and contemporaneous documents.
- Record provenance, date, edition, archive URL, and whether a document is complete or excerpted.

Immediate deliverable: source-provenance register and a scope statement; do not mix historical theology and modern political documents without explicit categories.

### TH_Uncategorized — triage before acquisition

Current visible relocation candidates include Baez-Stay/Rosetta material, bistable attractors, consciousness/qualia, entropy, double-slit, solitons, and historical documents. Some notes contain large raw HTML captures rather than clean source-preserving extracts.

Immediate deliverable:

- Create a proposed source-to-destination map.
- Flag duplicates by hash and content lineage.
- Keep originals until destinations and backlinks are verified.
- Do not use this vault as a landing zone for the next crawl.

## Suggested execution order

1. Mathematics — because it constrains what may honestly be called proved.
2. Theology — because it constrains whether the theological identifications are faithful.
3. Information Theory — because “information” currently carries several different meanings.
4. Philosophy of Science — because it governs the bridges.
5. Moral Neuroscience — because it is nearly empty and contains empirically testable claims.
6. Biophysics and Complex Systems — mechanisms of life, organization, repair, and emergence.
7. Cross Domain — consolidate the bridge ledger using the strengthened source vaults.
8. Physics — targeted hostile-review additions to an already large collection.
9. Scripture and Historical Documents — passage-level and event-level evidentiary anchoring.
10. Philosophy — audit the large existing corpus.
11. Uncategorized — controlled relocation proposal only.

## Crawl4AI handoff

Expected crawler repository: `D:\GitHub\crawl4ai`

Before crawling:

- Inspect its current scripts, manifests, output conventions, deduplication, robots/rate handling, and resume behavior.
- Approve a small representative pilot for one vault.
- Prefer primary and authoritative sources; record source type.
- Store crawl receipts and failures.
- Hash raw captures and preserve the raw/source layer separately from synthesized vault notes.
- Do not treat a successful download as evidence that a claim is true.
- Do not launch a full-domain crawl until the destination schema and pilot output have been reviewed.

## First proposed pilot

`TH_Mathematics`, limited to four packets:

1. Gödel/Tarski scope and misuse safeguards.
2. Noether theorem assumptions and open-system extensions.
3. Symplectic/Darboux/Casimir foundations.
4. Lean/formal-verification interpretation boundaries.

This pilot directly supports the framework's most vulnerable bridge language and is narrow enough to review by hand before scaling.
