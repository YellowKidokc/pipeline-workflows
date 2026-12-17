// ============================================
// AUDIENCE ROUTER COMPONENT
// Routes to different views based on audience tier
// ============================================

import { cn } from '@/lib/utils';
import type { Axiom, AudienceTier } from '@/types';
import { CenterContent } from './CenterContent';
import { EveryoneView } from './views/EveryoneView';
import { FilteredView } from './views/FilteredView';
import { ProofView } from './views/ProofView';

interface AudienceRouterProps {
  axiom: Axiom | undefined;
  tier: AudienceTier;
  onTierChange?: (tier: AudienceTier) => void;
}

export function AudienceRouter({ axiom, tier, onTierChange }: AudienceRouterProps) {
  if (!axiom) {
    return (
      <main className="flex-1 bg-background flex items-center justify-center">
        <div className="text-center">
          <p className="text-muted-foreground">Select an axiom to view details</p>
        </div>
      </main>
    );
  }

  // Render appropriate view based on audience tier
  switch (tier) {
    case 'everyone':
      return <EveryoneView axiom={axiom} onTierChange={onTierChange} />;
    
    case 'physicist':
      return (
        <FilteredView 
          axiom={axiom} 
          domains={['Physics', 'Quantum']} 
          tier="physicist"
          onTierChange={onTierChange}
        />
      );
    
    case 'theologian':
      return (
        <FilteredView 
          axiom={axiom} 
          domains={['Theology', 'Scripture']} 
          tier="theologian"
          onTierChange={onTierChange}
        />
      );
    
    case 'mathematician':
      return <ProofView axiom={axiom} onTierChange={onTierChange} />;
    
    case 'researcher':
    default:
      return <CenterContent axiom={axiom} onTierChange={onTierChange} />;
  }
}

// ============================================
// AUDIENCE TIER SELECTOR (header component)
// ============================================

import { Users, Atom, BookOpen, Sigma, Microscope } from 'lucide-react';

interface AudienceTierSelectorProps {
  currentTier: AudienceTier;
  onChange: (tier: AudienceTier) => void;
  className?: string;
}

const tierConfig: { id: AudienceTier; label: string; icon: React.ReactNode; color: string }[] = [
  { id: 'everyone', label: 'Everyone', icon: <Users className="w-4 h-4" />, color: 'text-muted-foreground' },
  { id: 'physicist', label: 'Physicist', icon: <Atom className="w-4 h-4" />, color: 'text-cyan-400' },
  { id: 'theologian', label: 'Theologian', icon: <BookOpen className="w-4 h-4" />, color: 'text-purple-400' },
  { id: 'mathematician', label: 'Mathematician', icon: <Sigma className="w-4 h-4" />, color: 'text-emerald-400' },
  { id: 'researcher', label: 'Researcher', icon: <Microscope className="w-4 h-4" />, color: 'text-gold' },
];

export function AudienceTierSelector({ currentTier, onChange, className }: AudienceTierSelectorProps) {
  return (
    <div className={cn('flex items-center gap-1 p-1 bg-muted/50 border border-border', className)}>
      <span className="text-xs text-muted-foreground uppercase tracking-wider px-2">View:</span>
      {tierConfig.map((tier) => (
        <button
          key={tier.id}
          onClick={() => onChange(tier.id)}
          className={cn(
            'flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-none transition-all',
            currentTier === tier.id
              ? 'bg-card border border-border text-foreground'
              : 'hover:bg-muted/50 text-muted-foreground'
          )}
        >
          <span className={tier.color}>{tier.icon}</span>
          <span className={currentTier === tier.id ? 'text-foreground' : ''}>{tier.label}</span>
        </button>
      ))}
    </div>
  );
}

// ============================================
// AUDIENCE BADGE (small indicator)
// ============================================

interface AudienceBadgeProps {
  tier: AudienceTier;
  className?: string;
}

export function AudienceBadge({ tier, className }: AudienceBadgeProps) {
  const config = tierConfig.find(t => t.id === tier);
  if (!config) return null;

  return (
    <div className={cn(
      'inline-flex items-center gap-1.5 px-2 py-1 bg-muted border border-border text-xs',
      className
    )}>
      <span className={config.color}>{config.icon}</span>
      <span className="text-muted-foreground">{config.label}</span>
    </div>
  );
}
