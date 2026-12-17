// ============================================
// CALLOUT SYSTEM
// Rigor, Scripture, and Physics callout boxes
// ============================================

import { cn } from '@/lib/utils';
import { AlertTriangle, BookOpen, Atom, Info } from 'lucide-react';
import type { Callout as CalloutType } from '@/types';

// ============================================
// RIGOR CALLOUT
// ============================================

interface RigorCalloutProps {
  title?: string;
  children: React.ReactNode;
  status?: 'validated' | 'open' | 'critical';
  killCondition?: string;
  className?: string;
}

export function RigorCallout({ 
  title = 'Rigor Note', 
  children, 
  status = 'validated',
  killCondition,
  className 
}: RigorCalloutProps) {
  return (
    <div className={cn(
      'p-4 border-l-2 bg-card',
      status === 'validated' && 'border-amber-400 bg-amber-500/5',
      status === 'open' && 'border-blue-400 bg-blue-500/5',
      status === 'critical' && 'border-red-400 bg-red-500/5',
      className
    )}>
      <div className="flex items-start gap-3">
        <AlertTriangle className={cn(
          'w-5 h-5 shrink-0 mt-0.5',
          status === 'validated' && 'text-amber-400',
          status === 'open' && 'text-blue-400',
          status === 'critical' && 'text-red-400',
        )} />
        <div className="flex-1">
          <div className={cn(
            'text-xs font-semibold uppercase tracking-wider mb-2',
            status === 'validated' && 'text-amber-400',
            status === 'open' && 'text-blue-400',
            status === 'critical' && 'text-red-400',
          )}>
            {title}
          </div>
          <div className="text-sm text-foreground/90">{children}</div>
          {killCondition && (
            <div className="mt-3 pt-3 border-t border-border/50">
              <span className="text-xs text-muted-foreground">Kill condition: </span>
              <span className="text-xs text-red-400">{killCondition}</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// ============================================
// SCRIPTURE CALLOUT
// ============================================

interface ScriptureCalloutProps {
  reference: string;
  content: string;
  mapping?: string;
  translation?: string;
  className?: string;
}

export function ScriptureCallout({ 
  reference, 
  content, 
  mapping,
  translation = 'ESV',
  className 
}: ScriptureCalloutProps) {
  return (
    <div className={cn(
      'p-4 border-l-2 border-blue-400 bg-blue-500/5',
      className
    )}>
      <div className="flex items-start gap-3">
        <BookOpen className="w-5 h-5 text-blue-400 shrink-0 mt-0.5" />
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xs font-semibold text-blue-400 uppercase tracking-wider">
              Scripture
            </span>
            <span className="text-xs text-muted-foreground">({translation})</span>
          </div>
          <blockquote className="text-sm text-foreground/90 italic mb-2">
            "{content}"
          </blockquote>
          <cite className="text-xs text-blue-400 not-italic">— {reference}</cite>
          {mapping && (
            <div className="mt-3 pt-3 border-t border-blue-400/20">
              <span className="text-xs text-muted-foreground">Structural mapping: </span>
              <span className="text-xs text-blue-400">{mapping}</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// ============================================
// PHYSICS CALLOUT
// ============================================

interface PhysicsCalloutProps {
  title?: string;
  children: React.ReactNode;
  equation?: string;
  source?: string;
  year?: number;
  className?: string;
}

export function PhysicsCallout({ 
  title = 'Physics',
  children, 
  equation,
  source,
  year,
  className 
}: PhysicsCalloutProps) {
  return (
    <div className={cn(
      'p-4 border-l-2 border-emerald-400 bg-emerald-500/5',
      className
    )}>
      <div className="flex items-start gap-3">
        <Atom className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xs font-semibold text-emerald-400 uppercase tracking-wider">
              {title}
            </span>
            {source && (
              <span className="text-xs text-muted-foreground">
                {source}{year && ` (${year})`}
              </span>
            )}
          </div>
          <div className="text-sm text-foreground/90">{children}</div>
          {equation && (
            <div className="mt-3 p-3 bg-emerald-500/10 border border-emerald-400/20">
              <code className="text-emerald-400 font-mono">{equation}</code>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// ============================================
// INFO CALLOUT
// ============================================

interface InfoCalloutProps {
  title?: string;
  children: React.ReactNode;
  className?: string;
}

export function InfoCallout({ 
  title = 'Note', 
  children, 
  className 
}: InfoCalloutProps) {
  return (
    <div className={cn(
      'p-4 border-l-2 border-muted bg-muted/20',
      className
    )}>
      <div className="flex items-start gap-3">
        <Info className="w-5 h-5 text-muted-foreground shrink-0 mt-0.5" />
        <div className="flex-1">
          <div className="text-xs font-semibold text-muted-foreground uppercase tracking-wider mb-2">
            {title}
          </div>
          <div className="text-sm text-foreground/90">{children}</div>
        </div>
      </div>
    </div>
  );
}

// ============================================
// GENERIC CALLOUT RENDERER
// ============================================

interface CalloutRendererProps {
  callout: CalloutType;
  className?: string;
}

export function CalloutRenderer({ callout, className }: CalloutRendererProps) {
  switch (callout.type) {
    case 'rigor':
      return (
        <RigorCallout 
          title={callout.title || 'Rigor Note'}
          className={className}
        >
          {callout.content}
        </RigorCallout>
      );
    
    case 'scripture':
      return (
        <ScriptureCallout
          reference={callout.reference || 'Unknown'}
          content={callout.content}
          mapping={callout.mapping}
          className={className}
        />
      );
    
    case 'physics':
      return (
        <PhysicsCallout
          title={callout.title || 'Physics'}
          equation={callout.reference}
          className={className}
        >
          {callout.content}
        </PhysicsCallout>
      );
    
    default:
      return (
        <InfoCallout title={callout.title} className={className}>
          {callout.content}
        </InfoCallout>
      );
  }
}

// ============================================
// MULTI-COLUMN LAYOUT
// ============================================

interface MultiColumnLayoutProps {
  layout: 'single' | 'dual' | 'quad';
  children: React.ReactNode[];
  className?: string;
}

export function MultiColumnLayout({ layout, children, className }: MultiColumnLayoutProps) {
  const gridCols = {
    single: 'grid-cols-1',
    dual: 'grid-cols-1 md:grid-cols-2',
    quad: 'grid-cols-1 md:grid-cols-2 lg:grid-cols-4',
  };

  return (
    <div className={cn('grid gap-4', gridCols[layout], className)}>
      {children.map((child, idx) => (
        <div key={idx} className="p-4 bg-card border border-border">
          {child}
        </div>
      ))}
    </div>
  );
}

// ============================================
// COMPARISON COLUMN
// ============================================

interface ComparisonColumnProps {
  domain: string;
  content: string;
  math?: string;
  highlight?: string;
  className?: string;
}

export function ComparisonColumn({ 
  domain, 
  content, 
  math, 
  highlight,
  className 
}: ComparisonColumnProps) {
  const domainColors: Record<string, string> = {
    Physics: 'text-cyan-400 border-cyan-400/30',
    Theology: 'text-purple-400 border-purple-400/30',
    Consciousness: 'text-pink-400 border-pink-400/30',
    Quantum: 'text-blue-400 border-blue-400/30',
    Scripture: 'text-amber-400 border-amber-400/30',
    Evidence: 'text-emerald-400 border-emerald-400/30',
    Information: 'text-orange-400 border-orange-400/30',
  };

  const colorClass = domainColors[domain] || 'text-muted-foreground border-border';

  return (
    <div className={cn('p-4 bg-card border', colorClass, className)}>
      <div className="text-xs font-semibold uppercase tracking-wider mb-3">
        {domain}
      </div>
      <p className="text-sm text-foreground mb-3">{content}</p>
      {math && (
        <div className="p-2 bg-muted/50 border-l-2 border-current">
          <code className="text-xs font-mono">{math}</code>
        </div>
      )}
      {highlight && (
        <div className="mt-3 pt-3 border-t border-current/20">
          <span className="text-xs text-muted-foreground">Key insight: </span>
          <span className="text-xs">{highlight}</span>
        </div>
      )}
    </div>
  );
}
