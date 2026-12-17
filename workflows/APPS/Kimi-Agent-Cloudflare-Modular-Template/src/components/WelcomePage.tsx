// ============================================
// WELCOME PAGE COMPONENT
// Landing page for each axiom with audience selection
// ============================================

import { cn } from '@/lib/utils';
import type { Axiom, AudienceTier } from '@/types';
import { RigorCard } from './RigorCard';
import { 
  Users, 
  Atom, 
  BookOpen, 
  Sigma, 
  Microscope, 
  ArrowRight,
  Quote,
  Lightbulb,
  Target
} from 'lucide-react';

interface WelcomePageProps {
  axiom: Axiom | undefined;
  onEnterDetails: (tier: AudienceTier) => void;
  totalAxioms?: number;
  className?: string;
}

// ============================================
// AUDIENCE SELECTION BUTTONS
// ============================================

interface AudienceButtonProps {
  tier: AudienceTier;
  label: string;
  description: string;
  icon: React.ReactNode;
  onClick: () => void;
  isRecommended?: boolean;
}

function AudienceButton({ tier: _tier, label, description, icon, onClick, isRecommended }: AudienceButtonProps) {
  return (
    <button
      onClick={onClick}
      className={cn(
        'group relative w-full p-4 text-left border rounded-none transition-all duration-200',
        'hover:border-gold/50 hover:bg-gold/5',
        isRecommended 
          ? 'border-gold/50 bg-gold/5' 
          : 'border-border bg-card'
      )}
    >
      {isRecommended && (
        <div className="absolute -top-2 left-4 px-2 py-0.5 bg-gold text-black text-xs font-bold uppercase tracking-wider">
          Recommended
        </div>
      )}
      
      <div className="flex items-start gap-4">
        <div className={cn(
          'w-10 h-10 flex items-center justify-center rounded-none shrink-0',
          'bg-muted group-hover:bg-gold/20 transition-colors'
        )}>
          {icon}
        </div>
        
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-1">
            <span className="text-sm font-semibold text-foreground">{label}</span>
            <ArrowRight className="w-4 h-4 text-muted-foreground opacity-0 group-hover:opacity-100 transition-opacity" />
          </div>
          <p className="text-xs text-muted-foreground">{description}</p>
        </div>
      </div>
    </button>
  );
}

// ============================================
// MAIN WELCOME PAGE
// ============================================

export function WelcomePage({ 
  axiom, 
  onEnterDetails, 
  totalAxioms = 188,
  className 
}: WelcomePageProps) {
  if (!axiom) {
    return (
      <main className={cn(
        'flex-1 bg-background flex items-center justify-center',
        className
      )}>
        <div className="text-center">
          <p className="text-muted-foreground">Select an axiom to begin</p>
        </div>
      </main>
    );
  }

  const audienceOptions: { tier: AudienceTier; label: string; description: string; icon: React.ReactNode }[] = [
    {
      tier: 'everyone',
      label: 'Everyone',
      description: 'Plain English, no math, no jargon — just the core idea',
      icon: <Users className="w-5 h-5 text-muted-foreground" />,
    },
    {
      tier: 'physicist',
      label: 'Physicist',
      description: 'Physics & Quantum mappings with equations and predictions',
      icon: <Atom className="w-5 h-5 text-cyan-400" />,
    },
    {
      tier: 'theologian',
      label: 'Theologian',
      description: 'Theology & Scripture mappings with doctrinal implications',
      icon: <BookOpen className="w-5 h-5 text-purple-400" />,
    },
    {
      tier: 'mathematician',
      label: 'Mathematician',
      description: 'Formal proofs, LaTeX, and dependency chains',
      icon: <Sigma className="w-5 h-5 text-emerald-400" />,
    },
    {
      tier: 'researcher',
      label: 'Full Researcher',
      description: 'Complete view: all mappings, objections, analytics',
      icon: <Microscope className="w-5 h-5 text-gold" />,
    },
  ];

  return (
    <main className={cn(
      'flex-1 bg-background overflow-y-auto custom-scrollbar animate-fade-in',
      className
    )}>
      <div className="max-w-4xl mx-auto px-8 py-10">
        {/* Header Section */}
        <div className="mb-8">
          {/* Breadcrumb */}
          <div className="flex items-center gap-2 text-xs text-muted-foreground mb-4">
            <span className="hover:text-gold cursor-pointer transition-colors">Master Index</span>
            <span>→</span>
            <span className="hover:text-gold cursor-pointer transition-colors">Spine</span>
            <span>→</span>
            <span className="text-gold">{axiom.id}</span>
          </div>

          {/* Title & Quote */}
          <div className="space-y-4">
            <h1 className="font-serif text-4xl font-bold text-foreground">
              {axiom.id} — {axiom.title}
            </h1>
            
            <div className="flex items-start gap-3 p-4 bg-muted/30 border-l-2 border-gold">
              <Quote className="w-5 h-5 text-gold shrink-0 mt-0.5" />
              <p className="text-lg text-foreground/90 italic leading-relaxed">
                "{axiom.formalStatement}"
              </p>
            </div>
          </div>
        </div>

        {/* Two Column Layout */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column - Rigor Card */}
          <div className="lg:col-span-1">
            <RigorCard 
              axiom={axiom} 
              totalAxioms={totalAxioms}
              className="sticky top-6"
            />
          </div>

          {/* Right Column - Content & Audience Selection */}
          <div className="lg:col-span-2 space-y-8">
            {/* Plain English Section */}
            {axiom.plainEnglish && (
              <section>
                <div className="flex items-center gap-2 mb-3">
                  <Lightbulb className="w-4 h-4 text-gold" />
                  <h2 className="text-sm font-semibold text-muted-foreground uppercase tracking-wider">
                    In Plain English
                  </h2>
                </div>
                <p className="text-foreground leading-relaxed">
                  {axiom.plainEnglish}
                </p>
              </section>
            )}

            {/* Analogy Section */}
            {axiom.analogy && (
              <section>
                <div className="flex items-center gap-2 mb-3">
                  <Target className="w-4 h-4 text-cyan-400" />
                  <h2 className="text-sm font-semibold text-muted-foreground uppercase tracking-wider">
                    The Analogy
                  </h2>
                </div>
                <div className="p-4 bg-cyan-500/5 border border-cyan-500/20 rounded-none">
                  <p className="text-foreground/90 leading-relaxed">
                    {axiom.analogy}
                  </p>
                </div>
              </section>
            )}

            {/* Why It Matters Section */}
            {axiom.whyMatters && (
              <section>
                <div className="flex items-center gap-2 mb-3">
                  <Target className="w-4 h-4 text-purple-400" />
                  <h2 className="text-sm font-semibold text-muted-foreground uppercase tracking-wider">
                    Why This Matters
                  </h2>
                </div>
                <p className="text-foreground leading-relaxed">
                  {axiom.whyMatters}
                </p>
              </section>
            )}

            {/* Divider */}
            <div className="border-t border-border pt-8">
              <h2 className="text-lg font-semibold text-foreground mb-2">
                How Deep Do You Want to Go?
              </h2>
              <p className="text-sm text-muted-foreground mb-6">
                Select your audience tier to see the axiom tailored to your background and interests.
              </p>

              {/* Audience Selection Grid */}
              <div className="grid grid-cols-1 gap-3">
                {audienceOptions.map((option) => (
                  <AudienceButton
                    key={option.tier}
                    tier={option.tier}
                    label={option.label}
                    description={option.description}
                    icon={option.icon}
                    onClick={() => onEnterDetails(option.tier)}
                    isRecommended={option.tier === 'everyone'}
                  />
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="mt-12 pt-6 border-t border-border">
          <div className="flex items-center justify-center gap-4 text-xs text-muted-foreground">
            <span>Theophysics Engine v2</span>
            <span>•</span>
            <span>Modular Axiom Platform</span>
            <span>•</span>
            <span>{axiom.id} {axiom.title}</span>
          </div>
        </div>
      </div>
    </main>
  );
}
