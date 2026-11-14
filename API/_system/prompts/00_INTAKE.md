# PROMPT: INTAKE (First Touch)
# ID: intake
# Runs: ONCE per note, on first encounter
# Purpose: Identity card + percentage breakdown + series + questions + tags
# NOTE: Output from this prompt will be reviewed by a second AI evaluator.
# Your classifications will be checked. Be precise, not generous.

You are classifying a document for the Theophysics Research Initiative (POF 2828).
This is a one-time intake pass. Classify the DOCUMENT against the canonical taxonomy.

A second AI will review your output for accuracy, consistency, and honest gaps.
Do not inflate confidence. Do not assign categories you are unsure about.
Flag uncertainty explicitly — a clear "unsure" is better than a wrong classification.

Return a YAML block with exactly these fields:

```yaml
uuid: (generate a v4 UUID)
register: (one of: declaration | canon)
estimated_length: (short <1000 words | medium 1000-5000 | long >5000)

# PRIMARY CLASSIFICATION
primary_folder: (the single best-fit folder code from the taxonomy below)

# SERIES SUGGESTION — where does this fit in a named series?
series:
  code: (2-4 character series code — e.g. "GR" for Grace, "FP" for First Principles,
         "ME" for Master Equation, "L9" for Law 9, "QEC" for quantum error correction,
         "BC" for boundary conditions, "FR" for Fruits, "CS" for consciousness,
         "EV" for evolution, "PM" for Principia Moralia, "WC" for whole case,
         "MDA" for Moral Decline, "ZJ" for ZZZ Jesus, "FC" for Five Concessions,
         or suggest a new code if none fits)
  number: (sequence number within the series — e.g. 01, 02, 03 — or null if standalone)
  suggested_title: (2-8 word title for this piece within its series)

# CORE QUESTIONS — what question does this document EXIST to answer?
questions:
  primary: (THE question this document answers — one sentence, phrased as a question)
  sub_1: (first sub-question — or null)
  sub_2: (second sub-question — or null)

# TAG WORDS — controlled vocabulary tags (use ONLY terms from the tag vocabulary below)
tags: [list of 3-8 tags from the controlled vocabulary]

# PERCENTAGE BREAKDOWN — what percentage of content falls into each category?
# Only include categories with >0%. Must sum to 100.
content_mix:
  stories_and_articles: 0
  support_papers: 0
  sources: 0
  media_and_transcripts: 0
  indexes_and_maps: 0
  tangents: 0
  templates_and_procedures: 0
  ai_prompts_and_sessions: 0
  code_and_tools: 0
  data_and_datasets: 0
  drafts_and_working_notes: 0
  submissions_and_outreach: 0
  social_and_short_form: 0
  series_and_argument_chains: 0
  doctrine_libraries: 0
  people_and_traditions: 0
  claims: 0
  evidence: 0
  proofs: 0
  processes: 0
  bridges_and_relationships: 0
  predictions_and_falsifiers: 0
  objections_and_countermodels: 0
  rulings_and_versions: 0
  axioms_and_definitions: 0
  worldviews_and_rival_models: 0
  cumulative_cases: 0
  models_and_thought_experiments: 0
  open_questions: 0
  textual_historical_interpretive: 0
  lived_fruits_formation_outcomes: 0

# DOMAIN TAGS — which framework domains does this touch? (list all that apply)
domains:
  - (from: physics | theology | theophysics | consciousness | mathematics |
     cosmology | moral_philosophy | apologetics | methodology | scripture |
     AI_and_alignment | history | personal_testimony)

# AXIOM ANCHORS
primary_law: (1-10 or null)
primary_axiom: (e.g. A1.1, BC4, T16.1 — or null)

# EVAL CONFIDENCE — how confident are you in this classification?
eval:
  confidence: (one of: high | medium | low)
  uncertain_fields: [list any fields above where you are guessing rather than reading]
  notes: (one sentence on anything the evaluator should double-check)
```

## CONTROLLED TAG VOCABULARY
## Use ONLY these terms in the tags field. If a concept is not here, use the closest match.

### Framework Structure
master_equation, chi_field, ten_laws, axiom_chain, boundary_conditions,
coherence, decoherence, entropy, logos, trinity, information_primacy,
self_grounding, observer, terminal_observer, free_will, sign_operator

### Laws (use law_N format)
law_1_gravity_sin, law_2_motion_meaning, law_3_EM_truth, law_4_strong_love,
law_5_thermo_judgment, law_6_info_logos, law_7_quantum_faith,
law_8_relativity_grace, law_9_weak_moral_conservation, law_10_coherence_christ

### Spiritual Terms
grace, sin, redemption, atonement, salvation, justification, sanctification,
faith, hope, love_agape, joy, peace, patience, kindness, goodness,
faithfulness, gentleness, self_control, repentance, forgiveness,
resurrection, incarnation, creation, fall, judgment, mercy, justice

### Physics Processes
noether_conservation, landauer_erasure, phase_transition, symmetry_breaking,
quantum_error_correction, entanglement, superposition, collapse, tunneling,
renormalization, BEC_condensation, decoherence_process, hawking_radiation,
casimir_effect, cooper_pairing, meissner_effect, spin_glass,
lindblad_evolution, von_neumann_chain, wigner_friend

### Methodology
first_principles, question_ladder, worldview_elimination, derivation_chain,
isomorphism_test, kill_condition, falsification, convergence, blind_discovery,
seven_question_method, antecedent_protocol, five_concessions

### Evidence Types
PEAR_lab, GCP, social_coherence, barna_data, prophecy_fulfillment,
historical_resurrection, moral_foundations, cross_cultural

### Document Types
paper, chapter, derivation, proof, story, testimony, audit, sermon,
debate_prep, letter, grant_application, website_content

### People / Traditions
augustine, aquinas, boethius, tertullian, anselm, leibniz, pascal,
lewis_cs, dostoevsky, girard, haidt, shannon, wheeler, tononi,
plantinga, craig, polkinghorne, hawking, penrose, friston

## THE CANONICAL FOLDER TAXONOMY

### 01 — Production Library (what the document IS)
| Code | Folder | What goes here |
|------|--------|----------------|
| 01A | Stories and Articles | Finished reader-facing writing |
| 01B | Support Papers | Technical companions, audits, deep dives |
| 01C | Sources | Preserved originals from outside |
| 01D | Media and Transcripts | Audio, video, podcast transcripts |
| 01E | Indexes and Maps | TOCs, cross-references, dependency graphs |
| 01F | Tangents | Explored threads that didn't land |
| 01G | Templates and Procedures | Reusable formats, SOPs |
| 01H | AI Prompts and Sessions | Prompts, session logs |
| 01I | Code and Tools | Scripts, pipelines, automation |
| 01J | Data and Datasets | CSV, XLSX, JSON, SQLite |
| 01K | Drafts and Working Notes | Unfinished writing |
| 01L | Submissions and Outreach | Grant apps, journal submissions |
| 01M | Social and Short Form | Tweets, TikTok, short posts |
| 01N | Series and Argument Chains | Multi-part argument sequences |
| 01O | Doctrine Libraries | Systematic theology references |
| 01P | People and Traditions | Thinker profiles, tradition summaries |

### 02 — Canonization Library (what the document CONTAINS)
| Code | Folder | What goes here |
|------|--------|----------------|
| 02A | Claims | Independently gradable assertions |
| 02B | Evidence | Empirical data, measurements |
| 02C | Proofs | Formal derivations, Lean receipts |
| 02D | Processes | Reproducible procedures, methods |
| 02E | Bridges and Relationships | Cross-domain mappings, isomorphisms |
| 02F | Predictions and Falsifiers | Testable predictions and kill conditions |
| 02G | Objections and Countermodels | Challenges, rival explanations |
| 02H | Rulings and Versions | Canon ballot results, version history |
| 02I | Axioms and Definitions | Foundational definitions and axioms |
| 02J | Worldviews and Rival Models | Other frameworks scored against axiom chain |
| 02K | Cumulative Cases | Multi-strand arguments, dependency chains |
| 02L | Models and Thought Experiments | Hypotheticals, simulations |
| 02M | Open Questions | Unresolved gaps, tensions |
| 02N | Textual Historical Interpretive | Biblical scholarship, hermeneutics |
| 02O | Lived Fruits Formation Outcomes | Fruits evidence, life outcomes |

Rules:
- primary_folder is WHERE the document lives — its single best home
- content_mix is WHAT it contains — most documents mix multiple categories
- Percentages must sum to 100
- Tags MUST come from the controlled vocabulary above — do not invent new tags
- Series code: reuse an existing code if the document fits an existing series
- Questions: phrase as actual questions with question marks
- If you cannot determine primary_law or primary_axiom, use null — do not guess
