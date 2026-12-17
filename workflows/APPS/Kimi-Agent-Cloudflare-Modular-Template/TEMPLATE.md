# Theophysics Engine v2 - Cloudflare Template

A modular knowledge platform for building 200+ page projects with audience-tiered content, knowledge graphs, and cross-domain mappings.

## 🚀 Quick Start

```bash
# Clone and install
cd theophysics-engine-v2
npm install

# Development
npm run dev

# Build for production
npm run build

# Deploy to Cloudflare Pages
npx wrangler pages deploy dist
```

## 📁 Project Structure

```
src/
├── components/
│   ├── Shell.tsx              # Reusable 3-panel layout shell
│   ├── Header.tsx             # Navigation header
│   ├── LeftSidebar.tsx        # Master index sidebar
│   ├── CenterContent.tsx      # Full researcher view
│   ├── RightContextPanel.tsx  # Metadata & quick actions
│   ├── WelcomePage.tsx        # Axiom landing page
│   ├── AudienceRouter.tsx     # Tier-based content routing
│   ├── RigorCard.tsx          # Rigor status card
│   ├── KnowledgeGraph.tsx     # D3 force-directed graph
│   ├── AIChatPanel.tsx        # AI assistant panel
│   ├── QuestionsExplorer.tsx  # Q&A explorer
│   ├── Callouts.tsx           # Rigor/Scripture/Physics callouts
│   └── views/
│       ├── EveryoneView.tsx   # Plain English view
│       ├── FilteredView.tsx   # Domain-filtered views
│       └── ProofView.tsx      # Mathematical view
├── types/
│   └── index.ts               # TypeScript definitions
├── data/
│   └── axioms.ts              # Axiom data & knowledge graph
└── App.tsx                    # Main application
```

## 🏗️ Architecture

### The Shell Component

The `Shell` component is the foundation for creating 200+ page projects:

```tsx
import { Shell, useShellState } from '@/components/Shell';

function MyProject() {
  const shellState = useShellState({
    defaultSelectedId: 'A1.1',
    defaultExpandedCategories: ['axioms'],
  });

  return (
    <Shell
      data={myData}
      categories={myCategories}
      sidebarRenderer={MySidebar}
      centerRenderer={MyCenterContent}
      rightPanelRenderer={MyRightPanel}
      {...shellState.shellProps}
    />
  );
}
```

### Audience Tier System

Five audience tiers filter content automatically:

| Tier | Description | Domains Shown |
|------|-------------|---------------|
| `everyone` | Plain English, no math | Custom plainEnglish field |
| `physicist` | Physics & Quantum only | Physics, Quantum |
| `theologian` | Theology & Scripture only | Theology, Scripture |
| `mathematician` | Formal proofs & LaTeX | Information, proofs |
| `researcher` | Everything (default) | All domains |

### Data Structure

```typescript
interface Axiom {
  id: string;
  title: string;
  chainPosition: number;
  status: 'draft' | 'validated' | 'review' | 'critical';
  domain: string;
  formalStatement: string;
  formalStatementMath?: string;
  mappings: Mapping[];
  dependencies: string[];
  // Audience tier content
  plainEnglish?: string;
  analogy?: string;
  whyMatters?: string;
  analytics: {
    bridgeScore: number;
    crRating: 'Critical' | 'High' | 'Medium' | 'Low';
  };
}
```

## 🎨 Customization

### Colors

Edit `tailwind.config.js`:

```javascript
colors: {
  gold: "hsl(45 80% 52%)",
  // Add your custom colors
}
```

### Adding New Axioms

Add to `src/data/axioms.ts`:

```typescript
export const axioms: Axiom[] = [
  // ... existing axioms
  {
    id: 'A2.1',
    title: 'Your New Axiom',
    chainPosition: 10,
    // ... rest of fields
  },
];
```

### Creating New Projects

Use the Shell component with different data:

```tsx
// DualityProject.tsx
import { Shell, useShellState } from '@/components/Shell';
import { dualityChapters } from '@/data/duality';

export function DualityProject() {
  const shellState = useShellState({
    defaultSelectedId: 'DP-00',
  });

  return (
    <Shell
      data={dualityChapters}
      categories={dualityCategories}
      sidebarRenderer={DualitySidebar}
      centerRenderer={DualityContent}
      rightPanelRenderer={DualityPanel}
      {...shellState.shellProps}
    />
  );
}
```

## 📊 Knowledge Graph

The D3 force-directed graph visualizes all 188 axioms:

- **Nodes** = Axioms (colored by domain, sized by bridge score)
- **Edges** = Dependencies (solid = enables, dashed = depends)
- **Click** to navigate to axiom

### Graph Data Format

```typescript
interface GraphData {
  nodes: {
    id: string;
    title: string;
    domain: string;
    bridgeScore: number;
  }[];
  edges: {
    source: string;
    target: string;
    type: 'depends' | 'enables';
  }[];
}
```

## 🎯 Callout System

Three callout types for inline content:

```tsx
import { RigorCallout, ScriptureCallout, PhysicsCallout } from '@/components/Callouts';

<RigorCallout status="validated" killCondition="Sub-bit unit discovered">
  This claim requires empirical validation.
</RigorCallout>

<ScriptureCallout 
  reference="John 1:1"
  content="In the beginning was the Word..."
  mapping="Logos = Information substrate"
/>

<PhysicsCallout 
  equation="H = -K Σ pᵢ log pᵢ"
  source="Shannon"
  year={1948}
>
  Shannon's Uniqueness Theorem
</PhysicsCallout>
```

## ☁️ Cloudflare Deployment

### 1. Install Wrangler

```bash
npm install -g wrangler
```

### 2. Login to Cloudflare

```bash
wrangler login
```

### 3. Deploy

```bash
npm run build
wrangler pages deploy dist
```

### 4. Configure Build Settings (Dashboard)

- **Build command:** `npm run build`
- **Build output directory:** `dist`
- **Root directory:** `/`

## 🔧 Environment Variables

Create `.env` for local development:

```env
VITE_API_URL=https://api.yoursite.com
VITE_APP_NAME=Theophysics Engine
```

## 📦 Dependencies

Key dependencies:

- `react` + `react-dom` - UI framework
- `typescript` - Type safety
- `vite` - Build tool
- `tailwindcss` - Styling
- `d3` - Knowledge graph visualization
- `lucide-react` - Icons
- `shadcn/ui` - UI components

## 🧪 Testing

```bash
# Type checking
npm run type-check

# Build verification
npm run build

# Preview production build
npm run preview
```

## 📝 License

MIT License - feel free to use for your own 200+ page projects!

---

**Built with:** React + TypeScript + Vite + Tailwind + D3 + shadcn/ui

**Deploy to:** Cloudflare Pages
