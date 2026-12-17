// ============================================
// THEOPHYSICS ENGINE v2 - TYPE DEFINITIONS
// Modular Axiom Platform with Audience Tiers
// ============================================

// --- Core Axiom Types ---

export interface Axiom {
  id: string;
  title: string;
  chainPosition: number;
  stage: number;
  tier: 'primitive' | 'derived' | 'definition' | 'lemma';
  status: 'draft' | 'validated' | 'review' | 'critical';
  domain: string;
  category: 'axiom' | 'definition' | 'lemma';
  assumes: Assumption[];
  formalStatement: string;
  formalStatementMath?: string;
  mappings: Mapping[];
  enables: Enable[];
  objections: Objection[];
  defeatConditions: DefeatCondition[];
  analytics: Analytics;
  dependencies: string[];
  tags: string[];
  // NEW: For Welcome Page & Audience Tiers
  plainEnglish?: string;
  analogy?: string;
  whyMatters?: string;
  sections?: AxiomSection[];
}

export interface AxiomSection {
  id: string;
  title: string;
  layout: 'single' | 'dual' | 'quad';
  columns?: ColumnContent[];
  callouts?: Callout[];
}

export interface ColumnContent {
  domain: string;
  content: string;
  math?: string;
}

export interface Callout {
  type: 'rigor' | 'scripture' | 'physics';
  title?: string;
  content: string;
  reference?: string;
  mapping?: string;
}

export interface Assumption {
  id: string;
  title: string;
  description: string;
  validated: boolean;
}

export interface Mapping {
  domain: string;
  mapping: string;
  status: 'grounded' | 'scripture' | 'suggest' | 'empirical' | 'shannon';
  source: string;
}

export interface Enable {
  id: string;
  title: string;
  type: string;
  description: string;
}

export interface Objection {
  id: number;
  title: string;
  objection: string;
  response: string;
  suggestion?: string;
}

export interface DefeatCondition {
  condition: string;
  status: 'no-empirical-defeat' | 'open' | 'resolved';
}

export interface Analytics {
  contradictions: number;
  bridgeScore: number;
  crRating: 'Critical' | 'High' | 'Medium' | 'Low';
  cooccurrence: Cooccurrence[];
}

export interface Cooccurrence {
  name: string;
  percentage: number;
  color: string;
}

export interface Category {
  id: string;
  name: string;
  items: AxiomSummary[];
}

export interface AxiomSummary {
  id: string;
  title: string;
  chainPosition: number;
  tier: string;
  status: string;
}

// --- Graph Types ---

export interface GraphNode {
  id: string;
  title: string;
  domain: string;
  bridgeScore: number;
  x?: number;
  y?: number;
  vx?: number;
  vy?: number;
  fx?: number | null;
  fy?: number | null;
}

export interface GraphEdge {
  source: string | GraphNode;
  target: string | GraphNode;
  type: 'depends' | 'enables';
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

// --- Audience Tier System ---

export type AudienceTier = 'everyone' | 'physicist' | 'theologian' | 'mathematician' | 'researcher';

export interface AudienceConfig {
  id: AudienceTier;
  label: string;
  description: string;
  icon: string;
  domains: string[];
}

// --- Shell Component Types ---

export interface ShellProps<T> {
  // Data
  data: T[];
  selectedId: string;
  categories: Category[];
  
  // Renderers
  sidebarRenderer: (props: SidebarRendererProps<T>) => React.ReactNode;
  centerRenderer: (props: CenterRendererProps<T>) => React.ReactNode;
  rightPanelRenderer: (props: RightPanelRendererProps<T>) => React.ReactNode;
  
  // State
  expandedCategories: string[];
  onToggleCategory: (id: string) => void;
  onSelectItem: (id: string) => void;
  
  // Optional
  headerContent?: React.ReactNode;
  footerContent?: React.ReactNode;
}

export interface SidebarRendererProps<T> {
  categories: Category[];
  selectedId: string;
  expandedCategories: string[];
  onSelectItem: (id: string) => void;
  onToggleCategory: (id: string) => void;
  data: T[];
}

export interface CenterRendererProps<T> {
  item: T | undefined;
  audienceTier?: AudienceTier;
  onAudienceChange?: (tier: AudienceTier) => void;
}

export interface RightPanelRendererProps<T> {
  item: T | undefined;
  onSelectItem: (id: string) => void;
  graphData?: GraphData;
}

// --- View Modes ---

export type ViewMode = 'axioms' | 'questions' | 'graph' | 'welcome';

// --- Knowledge Graph Types ---

export interface KnowledgeGraphProps {
  data: GraphData;
  selectedNodeId?: string;
  onNodeClick?: (nodeId: string) => void;
  width?: number;
  height?: number;
  className?: string;
}

// --- Rigor Card Types ---

export interface RigorCardProps {
  axiom: Axiom;
  totalAxioms?: number;
  onViewDetails?: () => void;
  onSelectAudience?: (tier: AudienceTier) => void;
}

// --- Welcome Page Types ---

export interface WelcomePageProps {
  axiom: Axiom;
  onEnterDetails: (tier: AudienceTier) => void;
}

// --- Project Template Types ---

export interface ProjectConfig {
  id: string;
  name: string;
  description: string;
  dataSource: string;
  icon: string;
  theme: {
    primary: string;
    secondary: string;
    accent: string;
  };
}
