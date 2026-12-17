import { useState, useEffect } from "react";
import { Link, useLocation } from "wouter";
import { Sidebar } from "@/components/sidebar";
import { motion, AnimatePresence } from "framer-motion";
import { getAxiomByIdentifier, getDependencies, getDependents, axioms } from "@/lib/axiom-data";
import { 
  ArrowLeft, 
  ArrowRight, 
  BookOpen, 
  CheckCircle2, 
  HelpCircle,
  Network,
  List,
  MessageSquare,
  Info
} from "lucide-react";
import { cn } from "@/lib/utils";

const DOMAIN_EXPLANATIONS: Record<string, string> = {
  "Primordial": "Fundamental concepts that form the basis of all existence and thought.",
  "Ontological": "Study of the nature of being, existence, or reality.",
  "Divine": "Axioms relating to the divine nature and theological structures.",
  "Spiritual": "The immaterial aspects of reality and consciousness.",
  "Human": "Nature of humanity, cognition, and our place in the chain.",
  "Material": "Physical reality, matter, and empirical structures.",
  "Relational": "Interconnections and relationships between entities.",
  "Laws": "Universal physical and metaphysical laws.",
  "Equations": "Formal mathematical expressions of reality.",
  "Eschatology": "Study of the final destiny of the soul and of humankind.",
  "Falsification": "Criteria and tests for framework integrity."
};

export default function Tier1Walkthrough({ params }: { params: { axiomId: string } }) {
  const [location, setLocation] = useLocation();
  const [comment, setComment] = useState("");
  const [comments, setComments] = useState<Record<string, string[]>>({});
  const currentId = params.axiomId || "AX-001";
  
  const currentAxiom = getAxiomByIdentifier(currentId);
  const upstream = currentAxiom ? getDependencies(currentAxiom.uuid) : [];
  const downstream = currentAxiom ? getDependents(currentAxiom.uuid) : [];
  
  const currentIndex = axioms.findIndex(a => a.identifier === currentId);
  
  const goToNext = () => {
    if (currentIndex < axioms.length - 1) {
      setLocation(`/tier-1/walkthrough/${axioms[currentIndex + 1].identifier}`);
    }
  };

  const goToPrev = () => {
    if (currentIndex > 0) {
      setLocation(`/tier-1/walkthrough/${axioms[currentIndex - 1].identifier}`);
    }
  };

  const handleAddComment = () => {
    if (!comment.trim()) return;
    setComments(prev => ({
      ...prev,
      [currentId]: [...(prev[currentId] || []), comment]
    }));
    setComment("");
  };

  if (!currentAxiom) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-background text-foreground">
        <div className="text-center">
          <h1 className="text-2xl font-bold mb-4">Axiom Not Found</h1>
          <Link href="/tier-1">
            <span className="text-primary hover:underline cursor-pointer">Return to Index</span>
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="flex min-h-screen bg-background text-foreground font-sans selection:bg-primary/20">
      <Sidebar />
      <main className="flex-1 ml-64 relative overflow-hidden flex flex-col">
        <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-5 pointer-events-none" />
        
        <div className="border-b border-white/5 bg-background/50 backdrop-blur-md sticky top-0 z-20 px-8 py-4 flex items-center justify-between">
          <div className="flex items-center gap-4">
            <Link href="/tier-1">
              <div className="p-2 rounded-full hover:bg-white/5 cursor-pointer transition-colors text-muted-foreground hover:text-primary">
                <List className="w-5 h-5" />
              </div>
            </Link>
            <div className="h-6 w-px bg-white/10" />
            <div className="flex flex-col">
              <span className="text-[10px] uppercase tracking-widest text-muted-foreground">Iron Chain Position: {currentAxiom.chain_position} of 188</span>
              <span className="text-sm font-display font-bold text-primary">{currentId}: {currentAxiom.name}</span>
            </div>
          </div>
        </div>

        <div className="flex-1 overflow-y-auto">
          <div className="max-w-5xl mx-auto px-8 py-12 pb-32">
            <div className="flex items-center gap-3 mb-8">
              <div className="group relative">
                <button className="flex items-center gap-2 px-3 py-1 bg-primary/10 rounded-full text-xs font-mono uppercase tracking-widest text-primary/70 hover:bg-primary/20 transition-colors">
                  {currentAxiom.domain}
                  <Info className="w-3 h-3" />
                </button>
                <div className="absolute bottom-full left-0 mb-2 w-64 p-3 bg-white text-black text-xs rounded-lg shadow-xl opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none z-30 border border-gray-200">
                  <p className="font-bold mb-1">{currentAxiom.domain} Domain</p>
                  {DOMAIN_EXPLANATIONS[currentAxiom.domain] || "No detailed explanation available for this domain."}
                </div>
              </div>
              <span className="text-xs text-muted-foreground/50">•</span>
              <span className="text-xs font-mono uppercase tracking-widest text-muted-foreground">
                {currentAxiom.type}
              </span>
            </div>

            <motion.div
              key={currentAxiom.uuid}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.4 }}
              className="mb-12"
            >
              <h1 className="text-5xl font-display font-bold text-foreground mb-6 leading-tight">
                {currentAxiom.name}
              </h1>
              
              <div className="bg-black/40 border-2 border-primary/30 rounded-xl p-8 mb-8 relative shadow-lg">
                <div className="absolute top-0 left-0 w-1 h-full bg-primary shadow-[0_0_15px_rgba(212,175,55,0.5)]" />
                <h3 className="text-sm font-mono uppercase tracking-widest text-primary/70 mb-4">Formal Statement</h3>
                <p className="text-xl md:text-2xl font-serif italic text-primary leading-relaxed">
                  "{currentAxiom.content}"
                </p>
              </div>

              <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                <div className="lg:col-span-2 space-y-8">
                  <section className="bg-black/20 p-8 rounded-xl border border-white/5 shadow-inner">
                    <h3 className="flex items-center gap-2 text-lg font-bold mb-4 text-white uppercase tracking-wider border-b border-white/10 pb-2">
                      <BookOpen className="w-4 h-4 text-primary" />
                      Physical Grounding
                    </h3>
                    <div className="text-white leading-relaxed whitespace-pre-wrap space-y-4">
                      {currentAxiom.physical_grounding}
                    </div>
                  </section>

                  <section className="bg-black/20 p-8 rounded-xl border border-primary/20 shadow-inner">
                    <h3 className="flex items-center gap-2 text-lg font-bold mb-4 text-white uppercase tracking-wider border-b border-white/10 pb-2">
                      <Network className="w-4 h-4 text-primary" />
                      Key Analogy & Context
                    </h3>
                    <div className="text-white italic whitespace-pre-wrap">
                      {currentAxiom.mathematical_form}
                    </div>
                  </section>

                  <div className="grid grid-cols-2 gap-4">
                    <section className="pt-8 border-t border-white/5">
                      <span className="text-xs font-mono uppercase tracking-widest text-muted-foreground block mb-4">Depends On (Upstream)</span>
                      <div className="flex flex-col gap-2">
                        {upstream.length > 0 ? upstream.map(dep => (
                          <Link key={dep.uuid} href={`/tier-1/walkthrough/${dep.identifier}`}>
                            <span className="p-2 bg-white hover:bg-primary/5 border border-gray-200 rounded-lg text-xs font-mono cursor-pointer transition-all block">
                              {dep.identifier}: {dep.name}
                            </span>
                          </Link>
                        )) : <span className="text-xs text-muted-foreground italic">No upstream dependencies (Foundational)</span>}
                      </div>
                    </section>

                    <section className="pt-8 border-t border-white/5">
                      <span className="text-xs font-mono uppercase tracking-widest text-muted-foreground block mb-4">Feeds Into (Downstream)</span>
                      <div className="flex flex-col gap-2">
                        {downstream.length > 0 ? downstream.map(dep => (
                          <Link key={dep.uuid} href={`/tier-1/walkthrough/${dep.identifier}`}>
                            <span className="p-2 bg-white hover:bg-primary/5 border border-gray-200 rounded-lg text-xs font-mono cursor-pointer transition-all block">
                              {dep.identifier}: {dep.name}
                            </span>
                          </Link>
                        )) : <span className="text-xs text-muted-foreground italic">No downstream dependencies</span>}
                      </div>
                    </section>
                  </div>
                </div>

                <div className="lg:col-span-1 space-y-6">
                  <div className="bg-black/30 border border-red-900/30 rounded-xl p-6 shadow-sm">
                    <h3 className="flex items-center gap-2 text-sm font-bold mb-4 text-red-400 uppercase tracking-wider">
                      <HelpCircle className="w-4 h-4" />
                      Defeat Conditions
                    </h3>
                    <div className="text-sm text-white leading-relaxed whitespace-pre-wrap space-y-4">
                      {currentAxiom.defeat_conditions}
                    </div>
                  </div>

                  <div className="bg-black/30 border border-white/10 rounded-xl p-6 shadow-sm">
                    <h3 className="flex items-center gap-2 text-sm font-bold mb-4 text-primary">
                      <MessageSquare className="w-4 h-4" />
                      Axiom Comments
                    </h3>
                    <div className="space-y-4 mb-4 max-h-60 overflow-y-auto">
                      {(comments[currentId] || []).map((c, i) => (
                        <div key={i} className="text-xs bg-white/5 p-3 rounded-lg border border-white/5 text-white/90">
                          {c}
                        </div>
                      ))}
                      {(!comments[currentId] || comments[currentId].length === 0) && (
                        <p className="text-xs text-muted-foreground italic text-center py-4">No comments yet. Be the first to object.</p>
                      )}
                    </div>
                    <div className="flex gap-2">
                      <textarea 
                        className="flex-1 bg-white/5 border border-white/10 rounded-md p-2 text-xs h-16 resize-none focus:outline-none focus:ring-1 focus:ring-primary/30 text-white"
                        placeholder="Leave a thought..."
                        value={comment}
                        onChange={(e) => setComment(e.target.value)}
                      />
                      <button 
                        onClick={handleAddComment}
                        className="bg-primary text-white p-2 rounded-md hover:bg-primary/90 self-end transition-colors"
                      >
                        <ArrowRight className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                </div>
              </div>

              {/* Navigation relocated to right side below main content */}
              <div className="mt-16 flex items-center justify-end gap-4 pt-8 border-t border-white/5">
                 <div className="flex flex-col items-end">
                    <span className="text-[10px] uppercase tracking-widest text-muted-foreground mb-1">Navigation</span>
                    <div className="flex items-center gap-2">
                      <button 
                        onClick={goToPrev}
                        disabled={currentIndex === 0}
                        className="flex items-center gap-2 px-6 py-3 rounded-xl border-2 border-gray-100 hover:border-primary/30 disabled:opacity-30 disabled:cursor-not-allowed transition-all hover:bg-white text-sm font-bold"
                      >
                        <ArrowLeft className="w-4 h-4" />
                        Previous
                      </button>
                      <button 
                        onClick={goToNext}
                        disabled={currentIndex === axioms.length - 1}
                        className="flex items-center gap-2 px-6 py-3 rounded-xl border-2 border-primary/20 hover:border-primary/50 disabled:opacity-30 disabled:cursor-not-allowed transition-all bg-primary text-white text-sm font-bold shadow-lg shadow-primary/20"
                      >
                        Next Axiom
                        <ArrowRight className="w-4 h-4" />
                      </button>
                    </div>
                 </div>
              </div>
            </motion.div>
          </div>
        </div>
      </main>
    </div>
  );
}
