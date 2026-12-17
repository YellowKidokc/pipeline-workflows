# Theophysics Framework

## Overview

Theophysics is a unified theoretical framework that bridges physics, theology, and information theory. The project posits that Information, not matter, is the fundamental substrate of reality. It applies rigorous tools from Algorithmic Information Theory, Thermodynamics, and Systems Theory to formalize theological concepts mathematically.

The framework is structured around 188 axioms organized into tiers, moving from foundational existence claims through divine attributes to practical applications. Core concepts include the "Logos Field" (χ) as the informational substrate of reality, a mathematical formalization of the Trinity as three operators, and Grace as an external negentropic input required for system stability.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React with TypeScript
- **Styling**: Tailwind CSS with shadcn/ui component library (New York style)
- **State Management**: TanStack React Query for server state
- **Build Tool**: Vite with custom plugins for Replit integration
- **Path Aliases**: `@/` maps to `client/src/`, `@shared/` maps to `shared/`

### Backend Architecture
- **Runtime**: Node.js with Express
- **Language**: TypeScript (ESM modules)
- **API Pattern**: RESTful endpoints
- **Session Management**: connect-pg-simple for PostgreSQL-backed sessions

### Data Storage
- **Database**: PostgreSQL
- **ORM**: Drizzle ORM with drizzle-zod for validation
- **Schema Location**: `shared/schema.ts`
- **Migrations**: Managed via `drizzle-kit push`

### Content Structure
The repository contains a knowledge base of markdown files organized by phase:
- `00_SEED/` - Foundational premises and starting points
- `01_ROOTS/` - Core definitions and theorems
- `03_SCAFFOLDING/` - Defensive architecture and linking protocols
- `04_MOTION/` - Equations, translations, and mathematical content
- `06_HORIZON/` - Experimental protocols and evidence
- `TIER_1/` - Canonical axiom files (AX-001 through AX-027+)
- `SOLVED_PROBLEMS_MASTER/` - Problem resolutions and cross-references
- `ACADEMIC_ONLY/` - Academic-level content

### Key Design Patterns
- **Axiom Chain**: 188 axioms in strict logical dependency order
- **Phase System**: Content organized by development phase (seed, roots, scaffolding, motion, horizon, etc.)
- **Cross-Domain Mapping**: Each axiom links across theology, physics, consciousness, and information theory domains
- **Evidence Bundles**: Empirical support organized by category

## External Dependencies

### Database
- PostgreSQL via `DATABASE_URL` environment variable
- Drizzle ORM for database operations
- connect-pg-simple for session storage

### UI Components
- Radix UI primitives (dialog, dropdown, tabs, toast, etc.)
- Lucide icons
- class-variance-authority for component variants
- cmdk for command palette functionality

### Build & Development
- Vite with React plugin
- @tailwindcss/vite for Tailwind integration
- Custom Replit plugins (cartographer, dev-banner, runtime-error-modal)
- tsx for TypeScript execution

### Validation
- Zod for schema validation
- @hookform/resolvers for form validation
- drizzle-zod for database schema validation