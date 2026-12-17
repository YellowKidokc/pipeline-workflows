import { Navigation } from "@/components/Navigation";
import { CoherenceMeter } from "@/components/CoherenceMeter";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import { motion } from "framer-motion";

const stories = [
  {
    part: "I",
    name: "Samuel",
    year: 1900,
    title: "The Baseline (High Constraint)",
    score: 98,
    desc: "A life defined by rigid external authority, agrarian rhythm, and deep community integration. High binding energy, low entropy.",
    quote: "The world was small, hard, and coherent."
  },
  {
    part: "II",
    name: "Henry",
    year: 1926,
    title: "The Decay Begins (Lag Phase)",
    score: 95,
    desc: "The Roaring 20s introduce the first major technological solvents. The car and radio begin to loosen the geographical binding.",
    quote: "Speed was the new virtue."
  },
  {
    part: "III",
    name: "William",
    year: 1950,
    title: "Peak Coherence (The Illusion)",
    score: 92,
    desc: "Post-war consensus creates a facade of absolute stability. High institutional trust masks the underlying fissures.",
    quote: "Everything was in its place, or so it seemed."
  },
  {
    part: "IV",
    name: "Thomas",
    year: 1974,
    title: "The Phase Transition (Collapse)",
    score: 75,
    desc: "The Great Decoupling. 1968-1973 shatters the old order. Authority collapses, inflation begins, divorce normalizes.",
    quote: "The center could not hold."
  },
  {
    part: "V",
    name: "Jacob",
    year: 1998,
    title: "The Aftermath (Normalization)",
    score: 45,
    desc: "The fragmented world is now the only known reality. High anxiety, low trust, digital isolation begins.",
    quote: "We were free, but we were alone."
  },
  {
    part: "VI",
    name: "Jacob",
    year: 2025,
    title: "The Choice (Voluntary Coherence)",
    score: 30,
    desc: "Total entropy. The system has reached heat death. The only path forward is a radical, voluntary return to constraints.",
    quote: "To build a wall is an act of love."
  }
];

export default function Narratives() {
  return (
    <div className="min-h-screen bg-background">
      <Navigation />
      
      <div className="container mx-auto px-4 py-16">
        <header className="mb-16 text-center max-w-3xl mx-auto">
          <Badge variant="outline" className="mb-4 text-primary border-primary/20">The Narrative Arc</Badge>
          <h1 className="text-4xl md:text-5xl font-serif font-bold text-foreground mb-6">
            Six Generations of Entropy
          </h1>
          <p className="text-xl text-muted-foreground">
            Tracing the lived experience of the "Great Decoupling" through six archetypal American lives. 
            We observe the shift from high-constraint/high-meaning to low-constraint/low-meaning.
          </p>
        </header>

        <div className="relative">
          {/* Timeline Line */}
          <div className="absolute left-4 md:left-1/2 top-0 bottom-0 w-px bg-border -ml-[0.5px]" />

          <div className="space-y-12">
            {stories.map((story, index) => (
              <motion.div 
                key={story.year}
                initial={{ opacity: 0, y: 50 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, margin: "-100px" }}
                transition={{ duration: 0.6 }}
                className={`relative flex flex-col md:flex-row gap-8 ${
                  index % 2 === 0 ? "md:text-right" : "md:flex-row-reverse md:text-left"
                }`}
              >
                {/* Timeline Dot */}
                <div className="absolute left-4 md:left-1/2 top-8 w-4 h-4 rounded-full bg-background border-4 border-primary z-10 -ml-[8px] md:-ml-[8px]" />

                {/* Content Side */}
                <div className="flex-1 pl-12 md:pl-0 md:pr-12 md:group-even:pl-12">
                  {index % 2 === 0 && (
                    <div className="hidden md:block">
                      <h2 className="text-6xl font-serif font-black text-muted-foreground/20 mb-2">{story.year}</h2>
                      <h3 className="text-2xl font-bold text-primary">{story.name}</h3>
                      <p className="font-serif italic text-muted-foreground mb-4">"{story.quote}"</p>
                    </div>
                  )}
                  {index % 2 !== 0 && (
                     <Card className="bg-card/50 backdrop-blur-sm border-primary/10 hover:border-primary/30 transition-colors">
                     <CardHeader>
                       <div className="text-sm uppercase tracking-widest text-muted-foreground mb-1">Part {story.part}</div>
                       <CardTitle className="text-xl font-serif">{story.title}</CardTitle>
                     </CardHeader>
                     <CardContent>
                       <p className="text-muted-foreground leading-relaxed mb-6">
                         {story.desc}
                       </p>
                       <CoherenceMeter score={story.score} size="sm" showBreakdown={false} />
                     </CardContent>
                   </Card>
                  )}
                </div>

                {/* Empty Side (Swap for mobile/desktop logic) */}
                <div className="flex-1 pl-12 md:pl-12 md:pr-0">
                  {index % 2 !== 0 && (
                    <div className="hidden md:block">
                      <h2 className="text-6xl font-serif font-black text-muted-foreground/20 mb-2">{story.year}</h2>
                      <h3 className="text-2xl font-bold text-primary">{story.name}</h3>
                      <p className="font-serif italic text-muted-foreground mb-4">"{story.quote}"</p>
                    </div>
                  )}
                  {index % 2 === 0 && (
                    <Card className="bg-card/50 backdrop-blur-sm border-primary/10 hover:border-primary/30 transition-colors">
                      <CardHeader>
                        <div className="text-sm uppercase tracking-widest text-muted-foreground mb-1">Part {story.part}</div>
                        <CardTitle className="text-xl font-serif">{story.title}</CardTitle>
                      </CardHeader>
                      <CardContent>
                        <p className="text-muted-foreground leading-relaxed mb-6">
                          {story.desc}
                        </p>
                        <div className="flex justify-end md:justify-start">
                          <CoherenceMeter score={story.score} size="sm" showBreakdown={false} />
                        </div>
                      </CardContent>
                    </Card>
                  )}
                  
                  {/* Mobile Only Header (Since we hid it above) */}
                  <div className="md:hidden -mt-8 mb-4">
                     <h2 className="text-4xl font-serif font-black text-muted-foreground/20">{story.year}</h2>
                     <h3 className="text-xl font-bold text-primary">{story.name}</h3>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
