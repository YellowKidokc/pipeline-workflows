import { Link } from "wouter";
import { Sidebar } from "@/components/sidebar";
import { motion } from "framer-motion";
import { axioms, phaseOrder } from "@/lib/axiom-data";
import { 
  Database, 
  ArrowLeft,
  CheckCircle2,
  Clock,
  PlayCircle
} from "lucide-react";
import { cn } from "@/lib/utils";

const PHASE_COLORS: Record<string, string> = {
  'Seed': 'bg-emerald-500',
  'Roots': 'bg-blue-500',
  'Bedrock': 'bg-amber-500',
  'Scaffolding': 'bg-purple-500',
  'Motion': 'bg-orange-500',
  'Momentum': 'bg-pink-500',
  'Horizon': 'bg-cyan-500',
  'Universal': 'bg-indigo-500'
};

const PHASE_DESCRIPTIONS: Record<string, string> = {
  'Seed': 'The primordial primitives. Self-evident starting points that require no prior proof.',
  'Roots': 'Ontological foundations that grow directly from the seeds of existence.',
  'Bedrock': 'The stable structural layer supporting the entire metaphysical framework.',
  'Scaffolding': 'The logical architecture required to build higher-level complexity.',
  'Motion': 'The transition from static structure to dynamic processes.',
  'Momentum': 'Axioms governing the continuous flow and development of systems.',
  'Horizon': 'The outer limits of the framework where it meets the unknown.',
  'Universal': 'Framework-wide integrity and falsification criteria.'
};

export default function Tier1View() {
  return (
    <div className="flex min-h-screen bg-background text-foreground font-sans selection:bg-primary/20">
      <Sidebar />
      <main className="flex-1 ml-64 relative overflow-hidden">
        <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-5 pointer-events-none" />
        
        <div className="container max-w-7xl mx-auto px-12 py-12 relative z-10">
          <div className="flex items-center justify-between mb-8">
            <div className="flex items-center gap-4">
              <Link href="/horizon">
                <div className="p-2 rounded-full hover:bg-white/5 cursor-pointer transition-colors text-muted-foreground hover:text-primary">
                  <ArrowLeft className="w-5 h-5" />
                </div>
              </Link>
              <div className="flex items-center gap-2 text-xs font-mono text-primary/50 uppercase tracking-widest">
                <Database className="w-4 h-4" />
                <span>Iron Chain Registry</span>
              </div>
            </div>

            <Link href="/tier-1/walkthrough/AX-001">
              <button className="flex items-center gap-2 bg-primary/10 hover:bg-primary/20 text-primary px-4 py-2 rounded-lg transition-all border border-primary/20 hover:border-primary/50 font-bold">
                <PlayCircle className="w-4 h-4" />
                <span className="text-sm">Enter the Chain</span>
              </button>
            </Link>
          </div>

          <header className="mb-12">
            <motion.div 
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.5 }}
            >
              <h1 className="text-4xl font-display font-bold text-foreground mb-4">
                The Foundation (Tier 1)
              </h1>
              <p className="text-lg text-muted-foreground max-w-3xl leading-relaxed">
                A complete map of the 188 axioms forming the load-bearing structure of Theophysics. Explore the sequential iron chain from primordial seed to universal laws.
              </p>
            </motion.div>
          </header>

          <div className="flex flex-col gap-16">
            {phaseOrder.map((phase, index) => {
              const phaseAxioms = axioms.filter(a => a.phase_semantic === phase);
              if (phaseAxioms.length === 0) return null;
              
              return (
                <motion.section 
                  key={phase}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.05, duration: 0.5 }}
                  className="relative"
                >
                  <div className="flex items-start gap-8">
                    <div className="hidden md:flex flex-col items-center mt-2">
                      <div className={cn("w-5 h-5 rounded-full border-2 bg-primary border-primary shadow-[0_0_10px_rgba(212,175,55,0.3)]")} />
                      {index !== phaseOrder.length - 1 && (
                        <div className="w-px h-full bg-primary/20 my-2 min-h-[150px]" />
                      )}
                    </div>

                    <div className="flex-1">
                      <div className="flex items-center gap-4 mb-4">
                        <div className={cn("w-1.5 h-10 rounded-full", PHASE_COLORS[phase] || 'bg-primary')} />
                        <div>
                          <div className="flex items-center gap-3 mb-1">
                             <h2 className="text-2xl font-display font-bold text-foreground tracking-tight">{phase}</h2>
                             <span className="text-[10px] font-mono bg-primary/5 text-primary/70 px-2 py-0.5 rounded border border-primary/10">PHASE {index + 1}</span>
                          </div>
                          <div className="flex items-center gap-3 text-xs font-mono text-muted-foreground">
                            <span>{phaseAxioms.length} Structural Axioms</span>
                          </div>
                        </div>
                      </div>

                      <p className="text-sm text-muted-foreground mb-8 pl-6 border-l-2 border-primary/10 leading-relaxed max-w-2xl">
                        {PHASE_DESCRIPTIONS[phase]}
                      </p>

                      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 pl-6">
                        {phaseAxioms.map((axiom) => (
                          <Link key={axiom.uuid} href={`/tier-1/walkthrough/${axiom.identifier}`}>
                            <div 
                              className="group p-5 rounded-xl border border-white/5 bg-white/[0.02] hover:bg-white/[0.05] hover:border-primary/20 transition-all cursor-pointer h-full flex flex-col"
                            >
                              <div className="flex items-center justify-between mb-3">
                                <span className="text-[10px] font-mono text-primary font-bold px-2 py-0.5 bg-primary/10 rounded">{axiom.identifier}</span>
                                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500 opacity-70" />
                              </div>
                              <h3 className="font-bold text-sm text-white group-hover:text-primary transition-colors flex-1 mb-3">{axiom.name}</h3>
                              <div className="text-[10px] uppercase tracking-widest text-muted-foreground/40 pt-3 border-t border-white/5 flex justify-between items-center">
                                <span>{axiom.type}</span>
                                <PlayCircle className="w-3 h-3 opacity-0 group-hover:opacity-100 transition-opacity text-primary" />
                              </div>
                            </div>
                          </Link>
                        ))}
                      </div>
                    </div>
                  </div>
                </motion.section>
              );
            })}
          </div>
        </div>
      </main>
    </div>
  );
}
