// ============================================
// FILTERED VIEW
// Domain-filtered view for Physicist & Theologian tiers
// ============================================

import { cn } from '@/lib/utils';
import type { Axiom, AudienceTier, Mapping } from '@/types';
import { AudienceTierSelector } from '../AudienceRouter';
import { 
  Atom, 
  BookOpen, 
  Check, 
  AlertTriangle,
  ExternalLink,
  Beaker,
  Scroll
} from 'lucide-react';

interface FilteredViewProps {
  axiom: Axiom;
  domains: string[];
  tier: 'physicist' | 'theologian';
  onTierChange?: (tier: AudienceTier) => void;
}

export function FilteredView({ axiom, domains, tier, onTierChange }: FilteredViewProps) {
  // Filter mappings to show only relevant domains
  const filteredMappings = axiom.mappings.filter(m => domains.includes(m.domain));
  
  // Get icon and colors based on tier
  const isPhysicist = tier === 'physicist';
  const TierIcon = isPhysicist ? Atom : BookOpen;
  const accentColor = isPhysicist ? 'cyan' : 'purple';
  const accentClass = isPhysicist ? 'text-cyan-400' : 'text-purple-400';
  const bgClass = isPhysicist ? 'bg-cyan-500/10' : 'bg-purple-500/10';
  const borderClass = isPhysicist ? 'border-cyan-500/20' : 'border-purple-500/20';

  return (
    <main className="flex-1 bg-background overflow-y-auto custom-scrollbar animate-fade-in">
      {/* Header with Tier Selector */}
      <div className="px-8 py-6 border-b border-border">
        <div className="flex items-center justify-between mb-4">
          {/* Breadcrumb */}
          <div className="flex items-center gap-2 text-xs text-muted-foreground">
            <span className="hover:text-gold cursor-pointer transition-colors">Master Index</span>
            <span>→</span>
            <span className="hover:text-gold cursor-pointer transition-colors">{axiom.id}</span>
            <span>→</span>
            <span className={accentClass}>{isPhysicist ? 'Physics View' : 'Theology View'}</span>
          </div>

          {/* Tier Selector */}
          {onTierChange && (
            <AudienceTierSelector currentTier={tier} onChange={onTierChange} />
          )}
        </div>

        {/* Title */}
        <div className="flex items-start gap-4">
          <div className={cn('w-12 h-12 flex items-center justify-center shrink-0', bgClass)}>
            <TierIcon className={cn('w-6 h-6', accentClass)} />
          </div>
          <div>
            <h1 className="font-serif text-3xl font-bold text-foreground mb-2">
              {axiom.id} — {axiom.title}
            </h1>
            <p className="text-lg text-muted-foreground">
              {axiom.formalStatement}
            </p>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-4xl mx-auto px-8 py-8">
        <div className="space-y-8">
          {/* Domain Mappings */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className={cn('w-8 h-8 flex items-center justify-center', bgClass)}>
                {isPhysicist ? <Beaker className={cn('w-4 h-4', accentClass)} /> : <Scroll className={cn('w-4 h-4', accentClass)} />}
              </div>
              <h2 className="text-lg font-semibold text-foreground">
                {isPhysicist ? 'Physics Mappings' : 'Theological Mappings'}
              </h2>
              <span className="text-xs text-muted-foreground">
                ({filteredMappings.length} found)
              </span>
            </div>

            {filteredMappings.length > 0 ? (
              <div className="space-y-3">
                {filteredMappings.map((mapping, idx) => (
                  <MappingCard 
                    key={idx} 
                    mapping={mapping} 
                    accentColor={accentColor}
                  />
                ))}
              </div>
            ) : (
              <div className={cn('p-6 border text-center', borderClass, bgClass)}>
                <p className="text-muted-foreground">
                  No {isPhysicist ? 'physics' : 'theological'} mappings available for this axiom.
                </p>
                <button
                  onClick={() => onTierChange?.('researcher')}
                  className="mt-3 text-sm text-gold hover:underline"
                >
                  View all mappings →
                </button>
              </div>
            )}
          </section>

          {/* Formal Statement */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-8 h-8 bg-muted flex items-center justify-center">
                <span className="text-sm font-mono text-muted-foreground">∑</span>
              </div>
              <h2 className="text-lg font-semibold text-foreground">Formal Statement</h2>
            </div>

            <div className="p-6 bg-card border border-border">
              <p className="text-foreground font-medium mb-4">{axiom.formalStatement}</p>
              {axiom.formalStatementMath && (
                <div className="p-4 bg-muted/50 border-l-2 border-gold">
                  <code className="text-gold font-mono">{axiom.formalStatementMath}</code>
                </div>
              )}
            </div>
          </section>

          {/* Dependencies */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-8 h-8 bg-muted flex items-center justify-center">
                <span className="text-sm font-mono text-muted-foreground">→</span>
              </div>
              <h2 className="text-lg font-semibold text-foreground">Dependencies</h2>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Assumes */}
              <div className="p-4 bg-card border border-border">
                <h3 className="text-sm font-medium text-muted-foreground uppercase tracking-wider mb-3">
                  Assumes
                </h3>
                <div className="space-y-2">
                  {axiom.assumes.map((assumption) => (
                    <div key={assumption.id} className="flex items-start gap-2">
                      <Check className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                      <div>
                        <span className="text-sm text-foreground">{assumption.title}</span>
                        <p className="text-xs text-muted-foreground">{assumption.description}</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Enables */}
              <div className="p-4 bg-card border border-border">
                <h3 className="text-sm font-medium text-muted-foreground uppercase tracking-wider mb-3">
                  Enables
                </h3>
                <div className="space-y-2">
                  {axiom.enables.slice(0, 4).map((enable) => (
                    <div key={enable.id} className="flex items-start gap-2">
                      <ExternalLink className="w-4 h-4 text-gold shrink-0 mt-0.5" />
                      <div>
                        <span className="text-sm text-foreground">{enable.id} — {enable.title}</span>
                        <p className="text-xs text-muted-foreground">{enable.description}</p>
                      </div>
                    </div>
                  ))}
                  {axiom.enables.length > 4 && (
                    <p className="text-xs text-muted-foreground pl-6">
                      +{axiom.enables.length - 4} more
                    </p>
                  )}
                </div>
              </div>
            </div>
          </section>

          {/* Objections (if any) */}
          {axiom.objections.length > 0 && (
            <section>
              <div className="flex items-center gap-3 mb-4">
                <div className="w-8 h-8 bg-red-500/10 flex items-center justify-center">
                  <AlertTriangle className="w-4 h-4 text-red-400" />
                </div>
                <h2 className="text-lg font-semibold text-foreground">Addressed Objections</h2>
                <span className="text-xs text-muted-foreground">
                  ({axiom.objections.length})
                </span>
              </div>

              <div className="space-y-3">
                {axiom.objections.map((objection) => (
                  <div key={objection.id} className="p-4 bg-card border border-border">
                    <div className="flex items-start gap-3 mb-3">
                      <span className="w-6 h-6 bg-red-500/20 text-red-400 flex items-center justify-center text-sm font-medium shrink-0">
                        {objection.id}
                      </span>
                      <span className="text-sm font-medium text-foreground">{objection.title}</span>
                    </div>
                    <div className="pl-9 space-y-2">
                      <p className="text-sm text-muted-foreground">{objection.objection}</p>
                      <p className="text-sm text-emerald-400">→ {objection.response}</p>
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}
        </div>
      </div>

      {/* Footer */}
      <div className="px-8 py-6 border-t border-border mt-8">
        <div className="flex items-center justify-center gap-4 text-xs text-muted-foreground">
          <span>Theophysics Engine v2</span>
          <span>•</span>
          <span className={accentClass}>{isPhysicist ? 'Physics View' : 'Theology View'}</span>
          <span>•</span>
          <span>{axiom.id}</span>
        </div>
      </div>
    </main>
  );
}

// ============================================
// MAPPING CARD COMPONENT
// ============================================

interface MappingCardProps {
  mapping: Mapping;
  accentColor: string;
}

function MappingCard({ mapping, accentColor: _accentColor }: MappingCardProps) {
  const statusColors: Record<string, string> = {
    grounded: 'bg-emerald-500/20 text-emerald-400',
    scripture: 'bg-purple-500/20 text-purple-400',
    suggest: 'bg-amber-500/20 text-amber-400',
    empirical: 'bg-blue-500/20 text-blue-400',
    shannon: 'bg-orange-500/20 text-orange-400',
  };

  const domainColors: Record<string, string> = {
    Physics: 'text-cyan-400',
    Theology: 'text-purple-400',
    Consciousness: 'text-pink-400',
    Quantum: 'text-blue-400',
    Scripture: 'text-amber-400',
    Evidence: 'text-emerald-400',
    Information: 'text-orange-400',
  };

  return (
    <div className="p-4 bg-card border border-border hover:border-gold/30 transition-colors">
      <div className="flex items-start justify-between gap-4">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <span className={cn('text-sm font-semibold', domainColors[mapping.domain] || 'text-foreground')}>
              {mapping.domain}
            </span>
            <span className={cn('text-xs px-2 py-0.5 rounded-full', statusColors[mapping.status])}>
              {mapping.status}
            </span>
          </div>
          <p className="text-foreground">{mapping.mapping}</p>
        </div>
        {mapping.source && (
          <div className="text-xs text-muted-foreground shrink-0">
            Source: {mapping.source}
          </div>
        )}
      </div>
    </div>
  );
}
