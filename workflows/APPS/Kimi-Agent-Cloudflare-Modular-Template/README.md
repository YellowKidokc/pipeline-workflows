# Theophysics Engine v2 🌌

A modular knowledge platform with audience-tiered content, interactive knowledge graphs, and cross-domain axiom mappings.

**Live Demo:** https://55pukxr7ow7iw.ok.kimi.link

## ✨ Features

- **🎯 Welcome Pages** - Every axiom gets a landing page with Rigor Card
- **👥 Audience Tiers** - 5 views: Everyone, Physicist, Theologian, Mathematician, Researcher
- **🕸️ Knowledge Graph** - D3 force-directed graph of all 188 axioms
- **📊 Rigor Cards** - Compact status summaries (bridge score, CR rating, dependencies)
- **💬 AI Chat Panel** - Built-in assistant for exploring concepts
- **❓ Questions Explorer** - Q&A interface for common inquiries
- **📢 Callout System** - Rigor, Scripture, and Physics callouts
- **🏗️ Modular Shell** - Reusable 3-panel architecture for 200+ pages

## 🚀 Quick Start

```bash
# Install dependencies
npm install

# Development server
npm run dev

# Production build
npm run build
```

## 📁 Architecture

```
src/
├── components/
│   ├── Shell.tsx           # Reusable 3-panel layout
│   ├── WelcomePage.tsx     # Axiom landing pages
│   ├── AudienceRouter.tsx  # Tier-based routing
│   ├── KnowledgeGraph.tsx  # D3 force-directed graph
│   └── ...
├── types/index.ts          # TypeScript definitions
├── data/axioms.ts          # 188 axioms with metadata
└── App.tsx                 # Main application
```

## 🎨 Audience Tiers

| Tier | Content |
|------|---------|
| **Everyone** | Plain English, analogies, "why it matters" |
| **Physicist** | Physics & Quantum mappings, equations |
| **Theologian** | Theology & Scripture, doctrinal implications |
| **Mathematician** | Formal proofs, LaTeX, dependency chains |
| **Researcher** | Everything - full data view |

## ☁️ Deploy to Cloudflare

```bash
# Build
npm run build

# Deploy with Wrangler
npx wrangler pages deploy dist
```

See [TEMPLATE.md](./TEMPLATE.md) for full documentation.

---

Built with React + TypeScript + Vite + Tailwind + D3
