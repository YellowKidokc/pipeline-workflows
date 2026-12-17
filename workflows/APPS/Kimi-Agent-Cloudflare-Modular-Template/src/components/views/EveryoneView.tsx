// ============================================
// EVERYONE VIEW
// Plain English explanation with no math/jargon
// ============================================

import type { Axiom, AudienceTier } from '@/types';
import { AudienceTierSelector } from '../AudienceRouter';
import { 
  Lightbulb, 
  Target, 
  ArrowRight, 
  BookOpen,
  Quote,
  Sparkles
} from 'lucide-react';

interface EveryoneViewProps {
  axiom: Axiom;
  onTierChange?: (tier: AudienceTier) => void;
}

export function EveryoneView({ axiom, onTierChange }: EveryoneViewProps) {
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
            <span className="text-gold">Welcome</span>
          </div>

          {/* Tier Selector */}
          {onTierChange && (
            <AudienceTierSelector currentTier="everyone" onChange={onTierChange} />
          )}
        </div>

        {/* Title */}
        <h1 className="font-serif text-3xl font-bold text-foreground mb-2">
          {axiom.id} — {axiom.title}
        </h1>

        {/* Simple Tagline */}
        <p className="text-lg text-muted-foreground">
          {axiom.formalStatement}
        </p>
      </div>

      {/* Content */}
      <div className="max-w-3xl mx-auto px-8 py-8">
        <div className="space-y-10">
          {/* Plain English Section */}
          <section className="animate-slide-up">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-gold/10 flex items-center justify-center">
                <Lightbulb className="w-5 h-5 text-gold" />
              </div>
              <h2 className="text-xl font-semibold text-foreground">What This Means</h2>
            </div>
            
            <div className="pl-13 ml-5 border-l-2 border-gold/30">
              <p className="text-foreground leading-relaxed text-lg pl-6">
                {axiom.plainEnglish || 
                  "This axiom establishes a foundational principle that other ideas build upon. " +
                  "It's been carefully validated and serves as a cornerstone of the Theophysics framework."
                }
              </p>
            </div>
          </section>

          {/* Analogy Section */}
          {axiom.analogy && (
            <section className="animate-slide-up" style={{ animationDelay: '0.1s' }}>
              <div className="flex items-center gap-3 mb-4">
                <div className="w-10 h-10 bg-cyan-500/10 flex items-center justify-center">
                  <Sparkles className="w-5 h-5 text-cyan-400" />
                </div>
                <h2 className="text-xl font-semibold text-foreground">Think Of It Like This</h2>
              </div>
              
              <div className="pl-13 ml-5">
                <div className="p-6 bg-cyan-500/5 border border-cyan-500/20 rounded-none">
                  <Quote className="w-6 h-6 text-cyan-400/50 mb-2" />
                  <p className="text-foreground/90 leading-relaxed text-lg italic">
                    {axiom.analogy}
                  </p>
                </div>
              </div>
            </section>
          )}

          {/* Why It Matters Section */}
          {axiom.whyMatters && (
            <section className="animate-slide-up" style={{ animationDelay: '0.2s' }}>
              <div className="flex items-center gap-3 mb-4">
                <div className="w-10 h-10 bg-purple-500/10 flex items-center justify-center">
                  <Target className="w-5 h-5 text-purple-400" />
                </div>
                <h2 className="text-xl font-semibold text-foreground">Why This Matters to You</h2>
              </div>
              
              <div className="pl-13 ml-5 border-l-2 border-purple-400/30">
                <p className="text-foreground leading-relaxed pl-6">
                  {axiom.whyMatters}
                </p>
              </div>
            </section>
          )}

          {/* Go Deeper Section */}
          <section className="animate-slide-up" style={{ animationDelay: '0.3s' }}>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-emerald-500/10 flex items-center justify-center">
                <BookOpen className="w-5 h-5 text-emerald-400" />
              </div>
              <h2 className="text-xl font-semibold text-foreground">Want to Go Deeper?</h2>
            </div>
            
            <div className="pl-13 ml-5">
              <p className="text-muted-foreground mb-4">
                This explanation kept things simple, but there's much more to explore:
              </p>
              
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <button
                  onClick={() => onTierChange?.('physicist')}
                  className="flex items-center gap-3 p-4 bg-card border border-border hover:border-cyan-400/50 transition-colors group"
                >
                  <ArrowRight className="w-4 h-4 text-muted-foreground group-hover:text-cyan-400 transition-colors" />
                  <span className="text-sm text-foreground">See the physics perspective</span>
                </button>
                
                <button
                  onClick={() => onTierChange?.('theologian')}
                  className="flex items-center gap-3 p-4 bg-card border border-border hover:border-purple-400/50 transition-colors group"
                >
                  <ArrowRight className="w-4 h-4 text-muted-foreground group-hover:text-purple-400 transition-colors" />
                  <span className="text-sm text-foreground">Explore theological connections</span>
                </button>
                
                <button
                  onClick={() => onTierChange?.('mathematician')}
                  className="flex items-center gap-3 p-4 bg-card border border-border hover:border-emerald-400/50 transition-colors group"
                >
                  <ArrowRight className="w-4 h-4 text-muted-foreground group-hover:text-emerald-400 transition-colors" />
                  <span className="text-sm text-foreground">View formal mathematics</span>
                </button>
                
                <button
                  onClick={() => onTierChange?.('researcher')}
                  className="flex items-center gap-3 p-4 bg-card border border-border hover:border-gold/50 transition-colors group"
                >
                  <ArrowRight className="w-4 h-4 text-muted-foreground group-hover:text-gold transition-colors" />
                  <span className="text-sm text-foreground">Full research view</span>
                </button>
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
          <span>Everyone View</span>
          <span>•</span>
          <span>{axiom.id}</span>
        </div>
      </div>
    </main>
  );
}
