// ============================================
// PROOF VIEW
// Formal mathematics view with LaTeX and dependencies
// ============================================

import { cn } from '@/lib/utils';
import type { Axiom, AudienceTier } from '@/types';
import { AudienceTierSelector } from '../AudienceRouter';
import { 
  Sigma, 
  GitBranch, 
  Check, 
  ArrowRight,
  Layers,
  GitCommit,
  Calculator
} from 'lucide-react';

interface ProofViewProps {
  axiom: Axiom;
  onTierChange?: (tier: AudienceTier) => void;
}

export function ProofView({ axiom, onTierChange }: ProofViewProps) {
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
            <span className="text-emerald-400">Mathematical View</span>
          </div>

          {/* Tier Selector */}
          {onTierChange && (
            <AudienceTierSelector currentTier="mathematician" onChange={onTierChange} />
          )}
        </div>

        {/* Title */}
        <div className="flex items-start gap-4">
          <div className="w-12 h-12 bg-emerald-500/10 flex items-center justify-center shrink-0">
            <Sigma className="w-6 h-6 text-emerald-400" />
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
          {/* Formal Statement Block */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-8 h-8 bg-emerald-500/10 flex items-center justify-center">
                <Calculator className="w-4 h-4 text-emerald-400" />
              </div>
              <h2 className="text-lg font-semibold text-foreground">Formal Statement</h2>
            </div>

            <div className="p-6 bg-card border border-emerald-500/30">
              <div className="mb-4">
                <span className="text-xs text-muted-foreground uppercase tracking-wider block mb-2">
                  Natural Language
                </span>
                <p className="text-foreground text-lg">{axiom.formalStatement}</p>
              </div>
              
              {axiom.formalStatementMath && (
                <div className="mt-4 pt-4 border-t border-border">
                  <span className="text-xs text-muted-foreground uppercase tracking-wider block mb-2">
                    Mathematical Formulation
                  </span>
                  <div className="p-4 bg-muted/50 border-l-2 border-emerald-400">
                    <code className="text-emerald-400 font-mono text-lg">
                      {axiom.formalStatementMath}
                    </code>
                  </div>
                </div>
              )}

              <div className="mt-4 flex items-center gap-4 text-xs text-muted-foreground">
                <span>Tier: <span className="text-emerald-400 capitalize">{axiom.tier}</span></span>
                <span>Stage: <span className="text-emerald-400">{axiom.stage}</span></span>
                <span>Chain Position: <span className="text-emerald-400">{axiom.chainPosition}</span></span>
              </div>
            </div>
          </section>

          {/* Dependency Chain */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-8 h-8 bg-emerald-500/10 flex items-center justify-center">
                <GitBranch className="w-4 h-4 text-emerald-400" />
              </div>
              <h2 className="text-lg font-semibold text-foreground">Dependency Chain</h2>
            </div>

            <div className="p-6 bg-card border border-border">
              {/* Prerequisites */}
              <div className="mb-6">
                <h3 className="text-sm font-medium text-muted-foreground uppercase tracking-wider mb-3">
                  Prerequisites (Assumes)
                </h3>
                {axiom.dependencies.length > 0 ? (
                  <div className="flex flex-wrap items-center gap-2">
                    {axiom.dependencies.map((depId, idx) => (
                      <div key={depId} className="flex items-center gap-2">
                        <span className="px-3 py-1.5 bg-muted border border-border text-sm font-mono text-foreground">
                          {depId}
                        </span>
                        {idx < axiom.dependencies.length - 1 && (
                          <ArrowRight className="w-4 h-4 text-muted-foreground" />
                        )}
                      </div>
                    ))}
                    <ArrowRight className="w-4 h-4 text-emerald-400" />
                    <span className="px-3 py-1.5 bg-emerald-500/10 border border-emerald-500/30 text-sm font-mono text-emerald-400">
                      {axiom.id}
                    </span>
                  </div>
                ) : (
                  <div className="flex items-center gap-2">
                    <span className="text-sm text-muted-foreground italic">No prerequisites</span>
                    <ArrowRight className="w-4 h-4 text-emerald-400" />
                    <span className="px-3 py-1.5 bg-emerald-500/10 border border-emerald-500/30 text-sm font-mono text-emerald-400">
                      {axiom.id}
                    </span>
                  </div>
                )}
              </div>

              {/* Enables */}
              <div>
                <h3 className="text-sm font-medium text-muted-foreground uppercase tracking-wider mb-3">
                  Enables (Forward Dependencies)
                </h3>
                {axiom.enables.length > 0 ? (
                  <div className="flex flex-wrap gap-2">
                    {axiom.enables.map((enable) => (
                      <span 
                        key={enable.id}
                        className="px-3 py-1.5 bg-muted border border-border text-sm font-mono text-foreground hover:border-gold/50 transition-colors cursor-pointer"
                      >
                        {enable.id}
                      </span>
                    ))}
                  </div>
                ) : (
                  <span className="text-sm text-muted-foreground italic">No forward dependencies</span>
                )}
              </div>
            </div>
          </section>

          {/* Proof Structure */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-8 h-8 bg-emerald-500/10 flex items-center justify-center">
                <Layers className="w-4 h-4 text-emerald-400" />
              </div>
              <h2 className="text-lg font-semibold text-foreground">Proof Structure</h2>
            </div>

            <div className="space-y-3">
              {/* Assumptions */}
              <div className="p-4 bg-card border border-border">
                <h3 className="text-sm font-medium text-muted-foreground uppercase tracking-wider mb-3">
                  Assumptions
                </h3>
                <div className="space-y-2">
                  {axiom.assumes.map((assumption, idx) => (
                    <div key={assumption.id} className="flex items-start gap-3">
                      <span className="w-6 h-6 bg-emerald-500/20 text-emerald-400 flex items-center justify-center text-xs font-mono shrink-0">
                        {idx + 1}
                      </span>
                      <div>
                        <span className="text-sm font-medium text-foreground">{assumption.title}</span>
                        <p className="text-xs text-muted-foreground">{assumption.description}</p>
                        {assumption.validated && (
                          <span className="inline-flex items-center gap-1 text-xs text-emerald-400 mt-1">
                            <Check className="w-3 h-3" /> Validated
                          </span>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Logical Flow */}
              <div className="p-4 bg-card border border-border">
                <h3 className="text-sm font-medium text-muted-foreground uppercase tracking-wider mb-3">
                  Logical Flow
                </h3>
                <div className="flex items-center gap-2 flex-wrap">
                  <GitCommit className="w-4 h-4 text-muted-foreground" />
                  <span className="text-sm text-muted-foreground">Given assumptions</span>
                  <ArrowRight className="w-4 h-4 text-emerald-400" />
                  <span className="text-sm text-muted-foreground">Apply definitions</span>
                  <ArrowRight className="w-4 h-4 text-emerald-400" />
                  <span className="text-sm text-emerald-400 font-medium">{axiom.id} holds</span>
                </div>
              </div>
            </div>
          </section>

          {/* Falsifiability */}
          {axiom.defeatConditions.length > 0 && (
            <section>
              <div className="flex items-center gap-3 mb-4">
                <div className="w-8 h-8 bg-red-500/10 flex items-center justify-center">
                  <GitCommit className="w-4 h-4 text-red-400" />
                </div>
                <h2 className="text-lg font-semibold text-foreground">Falsifiability Conditions</h2>
              </div>

              <div className="space-y-2">
                {axiom.defeatConditions.map((condition, idx) => (
                  <div 
                    key={idx}
                    className="flex items-center justify-between p-4 bg-card border border-border"
                  >
                    <span className="text-sm text-foreground">{condition.condition}</span>
                    <span className={cn(
                      'text-xs px-2 py-1 rounded-full',
                      condition.status === 'no-empirical-defeat' && 'bg-emerald-500/20 text-emerald-400',
                      condition.status === 'open' && 'bg-amber-500/20 text-amber-400',
                      condition.status === 'resolved' && 'bg-blue-500/20 text-blue-400',
                    )}>
                      {condition.status.replace(/-/g, ' ')}
                    </span>
                  </div>
                ))}
              </div>
            </section>
          )}

          {/* Analytics */}
          <section>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-8 h-8 bg-muted flex items-center justify-center">
                <BarChartIcon className="w-4 h-4 text-muted-foreground" />
              </div>
              <h2 className="text-lg font-semibold text-foreground">Analytics</h2>
            </div>

            <div className="grid grid-cols-3 gap-4">
              <div className="p-4 bg-card border border-border text-center">
                <div className="text-2xl font-bold text-gold">{axiom.analytics.bridgeScore}</div>
                <div className="text-xs text-muted-foreground uppercase tracking-wider mt-1">Bridge Score</div>
              </div>
              <div className="p-4 bg-card border border-border text-center">
                <div className={cn(
                  'text-2xl font-bold',
                  axiom.analytics.crRating === 'Critical' && 'text-red-400',
                  axiom.analytics.crRating === 'High' && 'text-amber-400',
                  axiom.analytics.crRating === 'Medium' && 'text-blue-400',
                  axiom.analytics.crRating === 'Low' && 'text-emerald-400',
                )}>
                  {axiom.analytics.crRating}
                </div>
                <div className="text-xs text-muted-foreground uppercase tracking-wider mt-1">CR Rating</div>
              </div>
              <div className="p-4 bg-card border border-border text-center">
                <div className="text-2xl font-bold text-red-400">{axiom.analytics.contradictions}</div>
                <div className="text-xs text-muted-foreground uppercase tracking-wider mt-1">Contradictions</div>
              </div>
            </div>
          </section>
        </div>
      </div>

      {/* Footer */}
      <div className="px-8 py-6 border-t border-border mt-8">
        <div className="flex items-center justify-center gap-4 text-xs text-muted-foreground">
          <span>Theophysics Engine v2</span>
          <span>•</span>
          <span className="text-emerald-400">Mathematical View</span>
          <span>•</span>
          <span>{axiom.id}</span>
        </div>
      </div>
    </main>
  );
}

function BarChartIcon({ className }: { className?: string }) {
  return (
    <svg className={className} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <rect x="3" y="12" width="4" height="9" />
      <rect x="10" y="5" width="4" height="16" />
      <rect x="17" y="8" width="4" height="13" />
    </svg>
  );
}
