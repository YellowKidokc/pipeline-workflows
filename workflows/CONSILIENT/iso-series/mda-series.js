/* ═══════════════════════════════════════════════════════════════
   SERIES WRAPPER — MDA
   The one file this series lives in. Every page reads it:
     • the series home (videos, audio, credentials, colors, every-page list, map)
     • every article page, through series-nav.js (sidebar, ← series home, prev/next)
     • later, the global scripts that build the site-wide glossary, media and axiom lists
   To add a page: add one line to its group. To add a video/audio: one line.
   axioms / terms / media: ids this series uses; global lists are built from these.
   ═══════════════════════════════════════════════════════════════ */
window.SERIES = {
 "schema_version": 1,
 "series": {
  "code": "MDA",
  "title": "The Moral Decline of America",
  "kicker": "Faith thru Physics · Move 1 — The Diagnosis",
  "tagline": "Nine domains. 125 years. Five generations. One coherence field.",
  "home": "/mda/",
  "colors": {
   "main": "#dc2626",
   "second": "#f59e0b",
   "dark": "#991b1b",
   "hover": "#ef4444"
  },
  "status": "published"
 },
 "credentials": [
  {
   "kind": "lean",
   "label": "Lean 4 Verified",
   "sub": "machine-checked proofs",
   "strong": "✓",
   "href": "https://faiththruphysics.com/lean4/"
  },
  {
   "kind": "z3",
   "label": "Z3 Checked",
   "sub": "solver-tested claims",
   "strong": "✓",
   "href": "https://faiththruphysics.com/proof-explorer/"
  },
  {
   "kind": "zen",
   "label": "Zenodo Papers",
   "sub": "published, DOI on record",
   "strong": "58",
   "href": "https://zenodo.org/communities/theophysics/"
  },
  {
   "kind": "iso",
   "label": "Isomorphisms Proved",
   "sub": "physics ↔ theology",
   "strong": "10",
   "href": "/isomorphism/"
  }
 ],
 "videos": [
  {
   "title": "Introduction & Nine Domains",
   "src": "https://pub-5b15c954dc1642f18573a365cf6dc2c5.r2.dev/video/intro-nine-domains.mp4"
  },
  {
   "title": "The Phase Transition",
   "src": "https://pub-5b15c954dc1642f18573a365cf6dc2c5.r2.dev/video/the-phase-transition.mp4"
  },
  {
   "title": "The Observer Collapsed",
   "src": "https://pub-5b15c954dc1642f18573a365cf6dc2c5.r2.dev/video/the-observer-collapsed.mp4"
  },
  {
   "title": "Semantic First Hypothesis",
   "src": "https://pub-5b15c954dc1642f18573a365cf6dc2c5.r2.dev/video/semantic-first-hypothesis.mp4"
  },
  {
   "title": "The Amish Proof",
   "src": "https://pub-5b15c954dc1642f18573a365cf6dc2c5.r2.dev/video/the-amish-proof.mp4"
  }
 ],
 "audio": [
  {
   "title": "Prologue — Six Generations",
   "length": "14 min",
   "src": ""
  },
  {
   "title": "Samuel — 1900",
   "length": "12 min",
   "src": ""
  },
  {
   "title": "Henry — 1926",
   "length": "14 min",
   "src": ""
  },
  {
   "title": "William — 1950",
   "length": "13 min",
   "src": ""
  },
  {
   "title": "Thomas — 1974",
   "length": "15 min",
   "src": ""
  },
  {
   "title": "Jacob — 1998",
   "length": "14 min",
   "src": ""
  },
  {
   "title": "Jacob — 2025",
   "length": "16 min",
   "src": ""
  }
 ],
 "groups": [
  {
   "id": "articles",
   "name": "The Physics of Decline",
   "parts": [
    {
     "code": "MDA-01",
     "title": "Anatomy of a Phase Transition",
     "href": "/mda/04-collapse-mechanisms/MDA-021-anatomy-of-phase-transition.html"
    },
    {
     "code": "MDA-02",
     "title": "Semantic Precursor — Language Fails First",
     "href": "/mda/04-collapse-mechanisms/MDA-024-semantic-collapse.html"
    },
    {
     "code": "MDA-03",
     "title": "Cognitive Decline & SAT Turnover",
     "href": "/mda/04-collapse-mechanisms/MDA-025-cognitive-decline.html"
    },
    {
     "code": "MDA-04",
     "title": "Spiritual & Psychological Collapse",
     "href": "/mda/04-collapse-mechanisms/MDA-026-spiritual-collapse.html"
    },
    {
     "code": "MDA-05",
     "title": "Moral Collapse — Violence & Distrust",
     "href": "/mda/04-collapse-mechanisms/MDA-022-cascade.html"
    },
    {
     "code": "MDA-06",
     "title": "Familial Disintegration & Divorce Revolution",
     "href": "/mda/04-collapse-mechanisms/MDA-023-coherence-cascade.html"
    },
    {
     "code": "MDA-07",
     "title": "Economic & Physical Lag",
     "href": "/mda/04-collapse-mechanisms/MDA-020-phase-transition.html"
    },
    {
     "code": "MDA-08",
     "title": "The Constitutional Unraveling",
     "href": "/mda/03-evidence-chronology/MDA-019-current-state-2024.html"
    },
    {
     "code": "MDA-09",
     "title": "The Declaration — Severing from the Source",
     "href": "/mda/03-evidence-chronology/MDA-018-great-decoupling-1968.html"
    },
    {
     "code": "MDA-10",
     "title": "Conclusion & Predictive Framework",
     "href": "/mda/03-evidence-chronology/MDA-017-unraveling-1960.html"
    }
   ]
  },
  {
   "id": "stories",
   "name": "The Lowe Family",
   "parts": [
    {
     "code": "S-00",
     "title": "An American Story in Six Generations",
     "href": "/mda/01-story-thread/MDA-001-story-introduction.html"
    },
    {
     "code": "S-01",
     "title": "Samuel — 1900",
     "href": "/mda/01-story-thread/MDA-002-samuel-1900.html"
    },
    {
     "code": "S-02",
     "title": "Henry — 1926",
     "href": "/mda/01-story-thread/MDA-008-henry-1926.html"
    },
    {
     "code": "S-03",
     "title": "William — 1950",
     "href": "/mda/01-story-thread/MDA-012-william-1950.html"
    },
    {
     "code": "S-04",
     "title": "Thomas — 1974",
     "href": "/mda/01-story-thread/MDA-016-thomas-1974.html"
    },
    {
     "code": "S-05",
     "title": "Jacob — 1998",
     "href": "/mda/03-evidence-chronology/MDA-015-long-decline.html"
    },
    {
     "code": "S-06",
     "title": "Jacob — 2025",
     "href": "/mda/03-evidence-chronology/MDA-019-current-state-2024.html"
    }
   ]
  },
  {
   "id": "decades",
   "name": "Timeline of American Coherence",
   "parts": [
    {
     "code": "",
     "title": "1900–1919",
     "href": "/mda/03-evidence-chronology/MDA-009-the-1900-baseline.html"
    },
    {
     "code": "",
     "title": "1920–1939",
     "href": "/mda/03-evidence-chronology/MDA-010-pre-modern-baseline.html"
    },
    {
     "code": "",
     "title": "1940–1949",
     "href": "/mda/03-evidence-chronology/MDA-013-peak-coherence-1940.html"
    },
    {
     "code": "",
     "title": "1950–1959",
     "href": "/mda/03-evidence-chronology/MDA-014-fissure-1950.html"
    },
    {
     "code": "",
     "title": "1960–1967",
     "href": "/mda/03-evidence-chronology/MDA-017-unraveling-1960.html"
    },
    {
     "code": "",
     "title": "1968–1973",
     "href": "/mda/03-evidence-chronology/MDA-018-great-decoupling-1968.html"
    },
    {
     "code": "",
     "title": "1974–2025",
     "href": "/mda/03-evidence-chronology/MDA-015-long-decline.html"
    },
    {
     "code": "",
     "title": "2024–2025",
     "href": "/mda/03-evidence-chronology/MDA-019-current-state-2024.html"
    }
   ]
  },
  {
   "id": "domains",
   "name": "Nine Domains",
   "parts": [
    {
     "code": "D-01",
     "title": "Family Structure",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-02",
     "title": "Religious Authority",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-03",
     "title": "Institutional Trust",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-04",
     "title": "Language & Culture",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-05",
     "title": "Education & Cognition",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-06",
     "title": "Economic & Household",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-07",
     "title": "Somatic & Psychological",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-08",
     "title": "Crime & Social Pathology",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    },
    {
     "code": "D-09",
     "title": "Constitutional & Legal",
     "href": "/mda/02-method-and-metrics/MDA-007-nine-domains.html"
    }
   ]
  }
 ],
 "libraries": {
  "videos": "/videos/?series=mda",
  "images": "/images/?series=mda",
  "audio": "/audio/?series=mda"
 },
 "axioms": [],
 "terms": [],
 "media": []
};
(window.ALL_SERIES=window.ALL_SERIES||[]).push(window.SERIES);
