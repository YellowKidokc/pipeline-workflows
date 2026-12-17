import { Navigation } from "@/components/Navigation";
import { CoherenceMeter } from "@/components/CoherenceMeter";
import { Button } from "@/components/ui/button";
import { ArrowRight, BookOpen, Scale, Users, TrendingDown } from "lucide-react";
import { Link } from "wouter";
import heroImage from "@assets/generated_images/abstract_visualization_of_social_fabric_weaving_together,_golden_threads,_dark_blue_background.png";
import { motion } from "framer-motion";
import { cn } from "@/lib/utils";

export default function Home() {
  return (
    <div className="min-h-screen bg-background font-sans selection:bg-accent selection:text-accent-foreground">
      <Navigation />

      {/* Hero Section */}
      <section className="relative min-h-[85vh] flex items-center justify-center overflow-hidden">
        {/* Background */}
        <div className="absolute inset-0 z-0">
          <img
            src={heroImage}
            alt="Social Coherence Abstract"
            className="w-full h-full object-cover opacity-90"
          />
          <div className="absolute inset-0 bg-gradient-to-b from-primary/80 via-primary/60 to-background" />
        </div>

        <div className="container relative z-10 px-4 grid md:grid-cols-2 gap-12 items-center">
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.8 }}
            className="text-left space-y-6"
          >
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-accent/20 border border-accent/30 text-accent text-sm font-medium backdrop-blur-sm">
              <span className="relative flex h-2 w-2">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-accent opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2 w-2 bg-accent"></span>
              </span>
              Project Status: Active Analysis
            </div>
            
            <h1 className="text-5xl md:text-7xl font-serif font-bold text-white leading-[1.1] tracking-tight">
              The Physics of <br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-accent to-amber-200">
                Moral Collapse
              </span>
            </h1>
            
            <p className="text-lg md:text-xl text-white/80 max-w-xl leading-relaxed">
              A quantitative analysis of American social coherence decline (1900-2025). 
              We track the phase transition from high-constraint order to low-constraint entropy.
            </p>

            <div className="flex flex-wrap gap-4 pt-4">
              <Link href="/analysis">
                <Button size="lg" className="bg-accent text-primary hover:bg-accent/90 font-semibold h-12 px-8">
                  Explore The Data <ArrowRight className="ml-2 h-4 w-4" />
                </Button>
              </Link>
              <Link href="/narratives">
                <Button size="lg" variant="outline" className="border-white/20 text-white bg-white/5 hover:bg-white/10 h-12 px-8">
                  Read The Stories
                </Button>
              </Link>
            </div>
          </motion.div>

          <motion.div 
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="flex justify-center md:justify-end"
          >
            <div className="bg-white/10 backdrop-blur-md border border-white/20 p-8 rounded-2xl shadow-2xl max-w-sm w-full text-center">
              <CoherenceMeter score={70.8} size="lg" className="text-white" label="Current Aggregate Score" />
              <div className="mt-6 pt-6 border-t border-white/10 text-white/80 text-sm space-y-2 text-left">
                <div className="flex justify-between">
                  <span>Defense (UTDGS)</span>
                  <span className="font-bold">49.7 / 100</span>
                </div>
                <div className="flex justify-between">
                  <span>Coherence (Fruits)</span>
                  <span className="font-bold">5.0 / 12</span>
                </div>
                <div className="mt-4 text-xs italic text-white/60">
                  "The system entered accelerating fragmentation between 1960-1973."
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Introduction Grid */}
      <section className="py-24 bg-background">
        <div className="container px-4 mx-auto">
          <div className="text-center max-w-3xl mx-auto mb-16">
            <h2 className="text-3xl md:text-4xl font-serif font-bold text-foreground mb-4">The Methodology</h2>
            <p className="text-muted-foreground text-lg">
              We do not ask "Is America more moral?" We ask "Is America more coherent?" 
              Using thermodynamic modeling, we track the structural integrity of society across three dimensions.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {[
              {
                icon: BookOpen,
                title: "Narrative Arc",
                desc: "Six generational stories tracing the shift from high-constraint Samuel (1900) to low-constraint Jacob (2025).",
                link: "/narratives",
                color: "bg-blue-500/10 text-blue-600"
              },
              {
                icon: TrendingDown,
                title: "Historical Analysis",
                desc: "Data-driven timeline of the 1968-1973 Phase Transition and the subsequent entropic cascade.",
                link: "/analysis",
                color: "bg-amber-500/10 text-amber-600"
              },
              {
                icon: Users,
                title: "The Control Group",
                desc: "Why the Amish maintained a Coherence Score of 82.2 while mainstream society collapsed to 70.8.",
                link: "/amish",
                color: "bg-emerald-500/10 text-emerald-600"
              }
            ].map((card, i) => (
              <Link key={i} href={card.link}>
                <motion.div 
                  whileHover={{ y: -5 }}
                  className="group cursor-pointer p-8 rounded-xl border border-border bg-card hover:shadow-lg transition-all h-full"
                >
                  <div className={cn("w-12 h-12 rounded-lg flex items-center justify-center mb-6", card.color)}>
                    <card.icon size={24} />
                  </div>
                  <h3 className="text-xl font-serif font-bold mb-3 group-hover:text-primary transition-colors">
                    {card.title}
                  </h3>
                  <p className="text-muted-foreground leading-relaxed">
                    {card.desc}
                  </p>
                  <div className="mt-6 flex items-center text-sm font-medium text-primary opacity-0 group-hover:opacity-100 transition-opacity transform translate-x-[-10px] group-hover:translate-x-0">
                    Learn more <ArrowRight className="ml-1 h-3 w-3" />
                  </div>
                </motion.div>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
