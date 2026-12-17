import { Navigation } from "@/components/Navigation";
import { CoherenceMeter } from "@/components/CoherenceMeter";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Badge } from "@/components/ui/badge";
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, BarChart, Bar, Legend } from "recharts";

const coherenceData = [
  { year: 1900, coherence: 98, entropy: 2 },
  { year: 1910, coherence: 97, entropy: 3 },
  { year: 1920, coherence: 95, entropy: 5 },
  { year: 1930, coherence: 94, entropy: 6 },
  { year: 1940, coherence: 93, entropy: 7 },
  { year: 1950, coherence: 92, entropy: 8 },
  { year: 1960, coherence: 88, entropy: 12 },
  { year: 1968, coherence: 75, entropy: 25 },
  { year: 1973, coherence: 68, entropy: 32 },
  { year: 1980, coherence: 60, entropy: 40 },
  { year: 1990, coherence: 55, entropy: 45 },
  { year: 2000, coherence: 45, entropy: 55 },
  { year: 2010, coherence: 38, entropy: 62 },
  { year: 2025, coherence: 30, entropy: 70 },
];

const fruitData = [
  { name: "Truth", value: 79.9, fill: "#0f172a" },
  { name: "Self-Control", value: 74.1, fill: "#1e293b" },
  { name: "Love", value: 72.5, fill: "#334155" },
  { name: "Faithfulness", value: 59.3, fill: "#475569" },
  { name: "Hope", value: 38.9, fill: "#64748b" },
  { name: "Grace", value: 37.0, fill: "#94a3b8" },
  { name: "Goodness", value: 36.5, fill: "#cbd5e1" },
  { name: "Humility", value: 36.1, fill: "#d97706" }, // Amber
  { name: "Unity", value: 25.9, fill: "#d97706" },
  { name: "Patience", value: 16.8, fill: "#ef4444" }, // Red
  { name: "Peace", value: 14.1, fill: "#ef4444" },
  { name: "Joy", value: 8.4, fill: "#ef4444" },
];

export default function Analysis() {
  return (
    <div className="min-h-screen bg-background">
      <Navigation />
      
      <div className="container mx-auto px-4 py-16">
        <header className="mb-12">
          <h1 className="text-4xl md:text-5xl font-serif font-bold text-foreground mb-4">
            The Physics of Collapse
          </h1>
          <p className="text-xl text-muted-foreground max-w-3xl">
            A quantitative breakdown of the 1960-1973 Phase Transition and the subsequent entropic cascade across social domains.
          </p>
        </header>

        <Tabs defaultValue="timeline" className="space-y-8">
          <TabsList className="grid w-full grid-cols-3 max-w-md">
            <TabsTrigger value="timeline">Timeline</TabsTrigger>
            <TabsTrigger value="domains">Domains</TabsTrigger>
            <TabsTrigger value="fruits">The Fruits</TabsTrigger>
          </TabsList>

          <TabsContent value="timeline" className="space-y-8">
            <Card>
              <CardHeader>
                <CardTitle>The Great Inverse: Coherence vs Entropy (1900-2025)</CardTitle>
                <CardDescription>
                  Visualizing the "Phase Transition" between 1968-1973 where structural order collapsed.
                </CardDescription>
              </CardHeader>
              <CardContent className="h-[400px]">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={coherenceData}>
                    <defs>
                      <linearGradient id="colorCoherence" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#d97706" stopOpacity={0.8}/>
                        <stop offset="95%" stopColor="#d97706" stopOpacity={0}/>
                      </linearGradient>
                      <linearGradient id="colorEntropy" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#ef4444" stopOpacity={0.8}/>
                        <stop offset="95%" stopColor="#ef4444" stopOpacity={0}/>
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" opacity={0.2} />
                    <XAxis dataKey="year" />
                    <YAxis />
                    <Tooltip 
                      contentStyle={{ backgroundColor: 'var(--card)', borderRadius: '8px', border: '1px solid var(--border)' }}
                    />
                    <Legend />
                    <Area 
                      type="monotone" 
                      dataKey="coherence" 
                      stroke="#d97706" 
                      fillOpacity={1} 
                      fill="url(#colorCoherence)" 
                      name="Social Coherence"
                    />
                    <Area 
                      type="monotone" 
                      dataKey="entropy" 
                      stroke="#ef4444" 
                      fillOpacity={1} 
                      fill="url(#colorEntropy)" 
                      name="System Entropy"
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>

            <div className="grid md:grid-cols-2 gap-8">
              <Card className="bg-muted/30">
                <CardHeader>
                  <CardTitle>The 1968-1973 Phase Transition</CardTitle>
                </CardHeader>
                <CardContent className="prose prose-sm dark:prose-invert">
                  <p>
                    Between 1960-1973, American society crossed a critical threshold. Multiple load-bearing couplings were severed in rapid succession, leading to a permanent state change.
                  </p>
                  <ul className="space-y-2 mt-4">
                    <li className="flex justify-between border-b border-border pb-2">
                      <span>1960</span> <span className="font-bold">FDA Approves Pill</span>
                    </li>
                    <li className="flex justify-between border-b border-border pb-2">
                      <span>1962</span> <span className="font-bold">Engel v. Vitale (Prayer)</span>
                    </li>
                    <li className="flex justify-between border-b border-border pb-2">
                      <span>1968</span> <span className="font-bold">Assassinations & Riots</span>
                    </li>
                    <li className="flex justify-between border-b border-border pb-2">
                      <span>1971</span> <span className="font-bold">Nixon Shock (Gold)</span>
                    </li>
                    <li className="flex justify-between pb-2">
                      <span>1973</span> <span className="font-bold">Roe v. Wade</span>
                    </li>
                  </ul>
                </CardContent>
              </Card>

              <Card className="bg-muted/30">
                 <CardHeader>
                  <CardTitle>The Thermodynamic Interpretation</CardTitle>
                </CardHeader>
                <CardContent className="prose prose-sm dark:prose-invert">
                  <p>
                    The "Chaos" of the 1970s was not a political failure. It was a <strong>Thermodynamic Inevitability</strong> caused by setting <em>h=0</em> (External Authority).
                  </p>
                  <p className="mt-4">
                    When you remove the constraints ($G$) from a system, Entropy ($S$) must maximize. We moved from a "Conserved System" (Gold, Covenant, Biology) to an "Open Loop System" (Fiat, Contract, Fluidity).
                  </p>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="fruits">
            <Card>
              <CardHeader>
                <CardTitle>Structural Invariants Analysis (The 12 Fruits)</CardTitle>
                <CardDescription>
                  Measuring the current health of the system across 12 metaphysical dimensions.
                </CardDescription>
              </CardHeader>
              <CardContent className="h-[500px]">
                <ResponsiveContainer width="100%" height="100%">
                   <BarChart layout="vertical" data={fruitData} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
                      <CartesianGrid strokeDasharray="3 3" opacity={0.1} horizontal={false} />
                      <XAxis type="number" domain={[0, 100]} />
                      <YAxis dataKey="name" type="category" width={100} />
                      <Tooltip 
                        cursor={{fill: 'transparent'}}
                        contentStyle={{ backgroundColor: 'var(--card)', borderRadius: '8px', border: '1px solid var(--border)' }}
                      />
                      <Bar dataKey="value" radius={[0, 4, 4, 0]} barSize={20}>
                        {/* 
                          We can't easily map colors per bar in simple Recharts without a custom shape or cell mapping, 
                          but the data includes a 'fill' property which Recharts v2+ supports in payload often, 
                          but standard is to map Cells.
                        */}
                      </Bar>
                   </BarChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
               <div className="p-6 border rounded-lg bg-card">
                 <h3 className="font-bold text-lg mb-2 text-primary">Strongest: Truth (79.9)</h3>
                 <p className="text-sm text-muted-foreground">High empirical grounding. The decline thesis is supported by measurable data. We know exactly what is happening.</p>
               </div>
               <div className="p-6 border rounded-lg bg-card">
                 <h3 className="font-bold text-lg mb-2 text-amber-600">Weakest: Joy (8.4)</h3>
                 <p className="text-sm text-muted-foreground">Limited positive resonance. The system diagnoses decay well but lacks the generative energy for renewal.</p>
               </div>
               <div className="p-6 border rounded-lg bg-card">
                 <h3 className="font-bold text-lg mb-2 text-primary">Grace Deficit (37.0)</h3>
                 <p className="text-sm text-muted-foreground">The system lacks repair mechanisms. Unlike the Amish, mainstream society cannot absorb errors without breaking.</p>
               </div>
            </div>
          </TabsContent>

           <TabsContent value="domains">
            <div className="grid md:grid-cols-2 gap-6">
              {[
                { name: "Family Structure", status: "Collapsed", desc: "Nuclear unit stability replaced by atomized individuals." },
                { name: "Monetary System", status: "Decoupled", desc: "Gold standard removed (1971), leading to phantom energy (inflation)." },
                { name: "Information", status: "High Entropy", desc: "Consensus reality fractured into polarized narratives." },
                { name: "Institutional Trust", status: "Eroded", desc: "Confidence in mediating structures near zero." },
              ].map((domain, i) => (
                <Card key={i}>
                  <CardHeader>
                    <div className="flex justify-between items-center">
                      <CardTitle>{domain.name}</CardTitle>
                      <Badge variant="destructive">{domain.status}</Badge>
                    </div>
                  </CardHeader>
                  <CardContent>
                    <p className="text-muted-foreground">{domain.desc}</p>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
