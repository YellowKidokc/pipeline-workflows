# Individual-paper report ownership

David's clarification, 2026-10-25: API folder classification and the program must agree about which work contributes to each paper's HTML. Keep individual-paper assembly ahead of collective congruence. Existing group folders and permanent station numbers are preserved.

The machine-readable report classifications live alongside the existing group policy in `API/_system/config/workspace.json`, under `report_groups` and `report_stations`. `console.py list` adds the resolved `report` metadata to its live station feed. Forge Home and Workspace display it; there is no additional station registry. A group classification describes ownership, not a claim that every station in the group already emits HTML.

| Folder / report family | Role in a paper | Existing assembly / boundary |
|---|---|---|
| `01_CKG` | Source understanding, synopsis, questions and argument context | V4 produces Markdown and a run receipt. Its HTML contribution remains to be connected. |
| `02_C_P_E_L` | Claims, proofs, evidence, Lean and source-linked atom records | `023B_HTML_ASSEMBLY` builds standalone atom HTML and an index. CPEL's Markdown-to-atom-JSON connection remains unfinished. Keep station 23B's permanent number. |
| `04_ACADEMIA` | Metrics, grading, statistics matrix and report section | `046_REPORT_COMBINE` combines station outputs into report HTML/workbook. Site packaging is separate. |
| `06_ATOMS` | Claim and axiom node records | Contributes records/cards; reuse atom rendering instead of inventing another atom schema. |
| `07_ARGUMENTS` | Arguments, strengths, objections and ledger | Contributes the argument segment; final integration not claimed. |
| `049_GAP_MAP` | Coverage gaps and prior-art matches | Classified explicitly despite living at API root. HTML view remains planned. |
| `08_API_DEEP` | Main integrated analytics | `057_API_DEEP/BACKSIDE/lib/reports.py` already builds `REPORT.html` plus ledger, Fruits, Master Equation, Lean and axiom reports. Extend this path rather than replace it with the Rust prototype. |

## Two top bars

`API/TOPBAR/topbar.html` is a workspace navigation prototype. It describes API Calls, Workflows, Assemblies, Reviews, Python and Settings, with an API Deep menu. Its own footer says no APIs connected: it is a layout reference, not an implemented orchestration contract.

David's separately supplied `TopbarOpenright.html` is the article shell and per-paper information/verification panel. That panel consumes article JSON. The two bars serve different surfaces and should not be substituted for each other.

## Next connection

The JSON-driven prototype in the sibling Rust repo's `api_all/HTML_TEMPLATES/PAPER_ANALYTICS` is a design and review-contract reference. Integrate its useful presentation/review behavior with existing API Deep and Academia builders. The group classification added here does not yet perform that integration, run calls, fabricate receipts or publish anything. Keep raw section JSON and run receipts; assemble the paper at checkpoints, allow processing elsewhere to continue, and tie David's review and AI review to the assembled version. A paper can have family-level report sections with multiple analytic subviews; the six prototype analytic tabs need not replace the actual station-family organization.
