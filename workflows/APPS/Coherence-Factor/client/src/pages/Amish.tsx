import { Navigation } from "@/components/Navigation";
import { CoherenceMeter } from "@/components/CoherenceMeter";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { CheckCircle2, XCircle, Shield } from "lucide-react";

export default function Amish() {
  return (
    <div className="min-h-screen bg-background">
      <Navigation />
      
      <div className="bg-slate-900 text-white py-20">
        <div className="container mx-auto px-4">
           <div className="max-w-4xl">
             <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-500/30 text-emerald-400 text-sm font-medium mb-6">
                <Shield size={14} />
                Control Group Analysis
             </div>
             <h1 className="text-4xl md:text-6xl font-serif font-bold mb-6">
               The Amish Anomaly
             </h1>
             <p className="text-xl text-slate-300 leading-relaxed max-w-2xl">
               While mainstream society scores 70.8 on the Coherence Index, the Amish consistently score <strong>82.2</strong>. 
               They prove that moral coherence is not historically inevitable, but structurally engineered.
             </p>
           </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-16 -mt-12">
        <div className="grid md:grid-cols-3 gap-8">
          <Card className="md:col-span-2 shadow-xl border-t-4 border-t-emerald-500">
             <CardHeader>
               <CardTitle>Comparative Coherence Metrics</CardTitle>
             </CardHeader>
             <CardContent>
               <Table>
                 <TableHeader>
                   <TableRow>
                     <TableHead className="w-[200px]">Coherence Property</TableHead>
                     <TableHead>Mainstream America</TableHead>
                     <TableHead className="text-emerald-700 font-bold">Amish Control Group</TableHead>
                   </TableRow>
                 </TableHeader>
                 <TableBody>
                   <TableRow>
                     <TableCell className="font-medium">Family Stability</TableCell>
                     <TableCell className="text-destructive"><div className="flex items-center gap-2"><XCircle size={14}/> Declining</div></TableCell>
                     <TableCell className="text-emerald-700 font-bold"><div className="flex items-center gap-2"><CheckCircle2 size={14}/> Stable (Divorce ~5%)</div></TableCell>
                   </TableRow>
                   <TableRow>
                     <TableCell className="font-medium">Religious Retention</TableCell>
                     <TableCell className="text-destructive"><div className="flex items-center gap-2"><XCircle size={14}/> &lt;40% Retention</div></TableCell>
                     <TableCell className="text-emerald-700 font-bold"><div className="flex items-center gap-2"><CheckCircle2 size={14}/> 85-95% Retention</div></TableCell>
                   </TableRow>
                   <TableRow>
                     <TableCell className="font-medium">Community Trust</TableCell>
                     <TableCell className="text-destructive"><div className="flex items-center gap-2"><XCircle size={14}/> Collapsing</div></TableCell>
                     <TableCell className="text-emerald-700 font-bold"><div className="flex items-center gap-2"><CheckCircle2 size={14}/> High (Mutual Aid)</div></TableCell>
                   </TableRow>
                   <TableRow>
                     <TableCell className="font-medium">Technology</TableCell>
                     <TableCell className="text-destructive"><div className="flex items-center gap-2"><XCircle size={14}/> Unbounded</div></TableCell>
                     <TableCell className="text-emerald-700 font-bold"><div className="flex items-center gap-2"><CheckCircle2 size={14}/> Filtered (Ordnung)</div></TableCell>
                   </TableRow>
                 </TableBody>
               </Table>
             </CardContent>
          </Card>

          <Card className="bg-slate-50 border-none shadow-inner">
             <CardContent className="pt-8 text-center flex flex-col items-center justify-center h-full">
               <CoherenceMeter score={82.2} size="lg" label="Amish Coherence Score" />
               <p className="mt-4 text-sm text-muted-foreground px-4">
                 Significantly higher than mainstream theoretical frameworks.
               </p>
             </CardContent>
          </Card>
        </div>

        <div className="mt-16 grid md:grid-cols-2 gap-12">
           <div>
             <h2 className="text-3xl font-serif font-bold mb-6">The System-Preservation Algorithm</h2>
             <div className="space-y-6">
                <div className="flex gap-4">
                  <div className="w-12 h-12 rounded-full bg-emerald-100 flex items-center justify-center shrink-0 text-emerald-700 font-bold">1</div>
                  <div>
                    <h3 className="font-bold text-lg">The Proximity Limit</h3>
                    <p className="text-muted-foreground">The horse and buggy acts as a governor on velocity. It enforces a 20-mile radius of interaction, ensuring social bonds remain physical and high-friction.</p>
                  </div>
                </div>
                <div className="flex gap-4">
                  <div className="w-12 h-12 rounded-full bg-emerald-100 flex items-center justify-center shrink-0 text-emerald-700 font-bold">2</div>
                  <div>
                    <h3 className="font-bold text-lg">The Ownership Distinction</h3>
                    <p className="text-muted-foreground">You can use a car (taxi), but you cannot own one. Ownership restructures life; access merely provides utility. This prevents the tool from becoming the master.</p>
                  </div>
                </div>
                <div className="flex gap-4">
                  <div className="w-12 h-12 rounded-full bg-emerald-100 flex items-center justify-center shrink-0 text-emerald-700 font-bold">3</div>
                  <div>
                    <h3 className="font-bold text-lg">The Mutual Aid Imperative</h3>
                    <p className="text-muted-foreground">Rejection of commercial insurance forces reliance on neighbors (Barn Raisings). Crisis becomes a bonding agent rather than a financial transaction.</p>
                  </div>
                </div>
             </div>
           </div>

           <div className="bg-slate-900 text-slate-300 p-8 rounded-xl">
             <h3 className="text-2xl font-serif text-white mb-4">Deep Research Finding</h3>
             <blockquote className="italic text-lg border-l-4 border-emerald-500 pl-4 mb-6">
               "The Amish do not reject technology because it is old; they reject it when it displaces human connection. They have successfully engineered a sociological membrane that filters entropy."
             </blockquote>
             <div className="space-y-4">
               <div className="flex justify-between items-center border-b border-white/10 pb-2">
                 <span>Doubling Time</span>
                 <span className="font-mono text-white">20-22 Years</span>
               </div>
               <div className="flex justify-between items-center border-b border-white/10 pb-2">
                 <span>Projected Population (2050)</span>
                 <span className="font-mono text-white">1,000,000+</span>
               </div>
               <div className="flex justify-between items-center pb-2">
                 <span>Retention Rate</span>
                 <span className="font-mono text-white">85-95%</span>
               </div>
             </div>
           </div>
        </div>
      </div>
    </div>
  );
}
