// ============================================
// RIGOR CARD COMPONENT
// Compact summary card for every axiom
// ============================================

import { cn } from '@/lib/utils';
import type { Axiom, AudienceTier } from '@/types';
import { Check, AlertTriangle, X, Shield, Link2, ArrowRight, BarChart3 } from 'lucide-react';

interface RigorCardProps {
  axiom: Axiom;
  totalAxioms?: number;
  onViewDetails?: () => void;
  onSelectAudience?: (tier: AudienceTier) => void;
  className?: string;
}

export function RigorCard({ 
  axiom, 
  totalAxioms = 188, 
  onViewDetails,
  onSelectAudience,
  className 
}: RigorCardProps) {
  const killConditionsCount = axiom.defeatConditions.length;
  const objectionsAnswered = axiom.objections.filter(o => o.response).length;
  const totalObjections = axiom.objections.length;

  return (
    <div className={cn(
      'bg-card border border-border rounded-none overflow-hidden',
      className
    )}>
      {/* Card Header */}
      <div className="px-5 py-4 border-b border-border bg-muted/20">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className={cn(
              'w-8 h-8 flex items-center justify-center rounded-none',
              axiom.status === 'validated' && 'bg-emerald-500/20 text-emerald-400',
              axiom.status === 'draft' && 'bg-amber-500/20 text-amber-400',
              axiom.status === 'review' && 'bg-blue-500/20 text-blue-400',
              axiom.status === 'critical' && 'bg-red-500/20 text-red-400',
            )}>
              <Shield className="w-4 h-4" />
            </div>
            <div>
              <span className="text-xs font-mono text-muted-foreground uppercase tracking-wider">
                Rigor Status
              </span>
              <div className="flex items-center gap-2">
                <span className={cn(
                  'text-sm font-semibold capitalize',
                  axiom.status === 'validated' && 'text-emerald-400',
                  axiom.status === 'draft' && 'text-amber-400',
                  axiom.status === 'review' && 'text-blue-400',
                  axiom.status === 'critical' && 'text-red-400',
                )}>
                  {axiom.status}
                </span>
                {axiom.status === 'validated' && <Check className="w-3.5 h-3.5 text-emerald-400" />}
              </div>
            </div>
          </div>
          <div className="text-right">
            <span className="text-xs font-mono text-muted-foreground uppercase tracking-wider">
              Position
            </span>
            <div className="text-sm font-semibold text-foreground">
              {axiom.chainPosition} <span className="text-muted-foreground">of</span> {totalAxioms}
            </div>
          </div>
        </div>
      </div>

      {/* Card Body */}
      <div className="p-5 space-y-4">
        {/* Dependency Row */}
        <div className="grid grid-cols-2 gap-4">
          <div className="flex items-center gap-3 p-3 bg-muted/30 rounded-none">
            <Link2 className="w-4 h-4 text-muted-foreground" />
            <div>
              <span className="text-xs text-muted-foreground uppercase tracking-wider">Depends On</span>
              <div className="text-sm font-medium text-foreground">
                {axiom.dependencies.length} {axiom.dependencies.length === 1 ? 'axiom' : 'axioms'}
              </div>
            </div>
          </div>
          <div className="flex items-center gap-3 p-3 bg-muted/30 rounded-none">
            <ArrowRight className="w-4 h-4 text-muted-foreground" />
            <div>
              <span className="text-xs text-muted-foreground uppercase tracking-wider">Enables</span>
              <div className="text-sm font-medium text-foreground">
                {axiom.enables.length} {axiom.enables.length === 1 ? 'axiom' : 'axioms'}
              </div>
            </div>
          </div>
        </div>

        {/* Scores Row */}
        <div className="grid grid-cols-3 gap-3">
          {/* Bridge Score */}
          <div className="p-3 bg-muted/30 rounded-none text-center">
            <span className="text-xs text-muted-foreground uppercase tracking-wider block mb-1">
              Bridge
            </span>
            <div className="flex items-baseline justify-center gap-1">
              <span className="text-xl font-bold text-gold">{axiom.analytics.bridgeScore}</span>
              <span className="text-xs text-muted-foreground">/10</span>
            </div>
          </div>

          {/* CR Rating */}
          <div className="p-3 bg-muted/30 rounded-none text-center">
            <span className="text-xs text-muted-foreground uppercase tracking-wider block mb-1">
              CR Rating
            </span>
            <span className={cn(
              'text-sm font-bold',
              axiom.analytics.crRating === 'Critical' && 'text-red-400',
              axiom.analytics.crRating === 'High' && 'text-amber-400',
              axiom.analytics.crRating === 'Medium' && 'text-blue-400',
              axiom.analytics.crRating === 'Low' && 'text-emerald-400',
            )}>
              {axiom.analytics.crRating}
            </span>
          </div>

          {/* Domain */}
          <div className="p-3 bg-muted/30 rounded-none text-center">
            <span className="text-xs text-muted-foreground uppercase tracking-wider block mb-1">
              Domain
            </span>
            <span className="text-sm font-medium text-foreground capitalize">
              {axiom.domain}
            </span>
          </div>
        </div>

        {/* Kill Conditions & Objections */}
        <div className="space-y-2">
          {/* Kill Conditions */}
          <div className="flex items-center justify-between p-2 bg-muted/20 rounded-none">
            <div className="flex items-center gap-2">
              <X className="w-3.5 h-3.5 text-red-400" />
              <span className="text-xs text-muted-foreground">Kill Conditions</span>
            </div>
            <span className={cn(
              'text-xs font-medium',
              killConditionsCount === 0 ? 'text-emerald-400' : 'text-amber-400'
            )}>
              {killConditionsCount}
            </span>
          </div>

          {/* Objections */}
          <div className="flex items-center justify-between p-2 bg-muted/20 rounded-none">
            <div className="flex items-center gap-2">
              <AlertTriangle className="w-3.5 h-3.5 text-amber-400" />
              <span className="text-xs text-muted-foreground">Objections Answered</span>
            </div>
            <span className={cn(
              'text-xs font-medium',
              totalObjections === 0 
                ? 'text-emerald-400' 
                : objectionsAnswered === totalObjections 
                  ? 'text-emerald-400' 
                  : 'text-amber-400'
            )}>
              {objectionsAnswered}/{totalObjections}
            </span>
          </div>
        </div>
      </div>

      {/* Card Footer - Actions */}
      {(onViewDetails || onSelectAudience) && (
        <div className="px-5 py-3 border-t border-border bg-muted/10">
          <div className="flex items-center gap-3">
            {onViewDetails && (
              <button
                onClick={onViewDetails}
                className="flex-1 flex items-center justify-center gap-2 px-4 py-2 bg-gold/10 hover:bg-gold/20 text-gold text-sm font-medium rounded-none transition-colors"
              >
                <BarChart3 className="w-4 h-4" />
                View Full Details
              </button>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

// ============================================
// COMPACT RIGOR BADGE (for lists)
// ============================================

interface RigorBadgeProps {
  axiom: Axiom;
  showBridge?: boolean;
  showCR?: boolean;
  className?: string;
}

export function RigorBadge({ axiom, showBridge = true, showCR = true, className }: RigorBadgeProps) {
  return (
    <div className={cn('flex items-center gap-2', className)}>
      {/* Status Dot */}
      <div className={cn(
        'w-2 h-2 rounded-full',
        axiom.status === 'validated' && 'bg-emerald-500',
        axiom.status === 'draft' && 'bg-amber-500',
        axiom.status === 'review' && 'bg-blue-500',
        axiom.status === 'critical' && 'bg-red-500'
      )} />

      {/* Bridge Score */}
      {showBridge && (
        <span className="text-xs text-gold font-mono">
          B{axiom.analytics.bridgeScore}
        </span>
      )}

      {/* CR Rating */}
      {showCR && (
        <span className={cn(
          'text-xs font-mono',
          axiom.analytics.crRating === 'Critical' && 'text-red-400',
          axiom.analytics.crRating === 'High' && 'text-amber-400',
          axiom.analytics.crRating === 'Medium' && 'text-blue-400',
          axiom.analytics.crRating === 'Low' && 'text-emerald-400',
        )}>
          {axiom.analytics.crRating.charAt(0)}
        </span>
      )}
    </div>
  );
}

// ============================================
// RIGOR BAR (horizontal summary)
// ============================================

interface RigorBarProps {
  axiom: Axiom;
  totalAxioms?: number;
  className?: string;
}

export function RigorBar({ axiom, totalAxioms = 188, className }: RigorBarProps) {
  return (
    <div className={cn(
      'flex items-center gap-4 px-4 py-2 bg-card border border-border rounded-none',
      className
    )}>
      {/* Chain Position */}
      <div className="flex items-center gap-2">
        <span className="text-xs text-muted-foreground uppercase tracking-wider">Position</span>
        <span className="text-sm font-mono text-foreground">
          {axiom.chainPosition}/{totalAxioms}
        </span>
      </div>

      <div className="w-px h-4 bg-border" />

      {/* Status */}
      <div className="flex items-center gap-2">
        <span className="text-xs text-muted-foreground uppercase tracking-wider">Status</span>
        <span className={cn(
          'text-sm font-medium capitalize',
          axiom.status === 'validated' && 'text-emerald-400',
          axiom.status === 'draft' && 'text-amber-400',
          axiom.status === 'review' && 'text-blue-400',
          axiom.status === 'critical' && 'text-red-400',
        )}>
          {axiom.status}
        </span>
      </div>

      <div className="w-px h-4 bg-border" />

      {/* Bridge Score */}
      <div className="flex items-center gap-2">
        <span className="text-xs text-muted-foreground uppercase tracking-wider">Bridge</span>
        <span className="text-sm font-mono text-gold">{axiom.analytics.bridgeScore}/10</span>
      </div>

      <div className="w-px h-4 bg-border" />

      {/* Dependencies */}
      <div className="flex items-center gap-2">
        <span className="text-xs text-muted-foreground uppercase tracking-wider">Deps</span>
        <span className="text-sm font-mono text-foreground">{axiom.dependencies.length}</span>
      </div>

      <div className="w-px h-4 bg-border" />

      {/* Enables */}
      <div className="flex items-center gap-2">
        <span className="text-xs text-muted-foreground uppercase tracking-wider">Enables</span>
        <span className="text-sm font-mono text-foreground">{axiom.enables.length}</span>
      </div>
    </div>
  );
}
