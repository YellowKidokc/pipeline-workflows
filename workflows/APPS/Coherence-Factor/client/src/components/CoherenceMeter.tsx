import { motion } from "framer-motion";
import { cn } from "@/lib/utils";

interface CoherenceMeterProps {
  score: number; // 0-100
  label?: string;
  size?: "sm" | "md" | "lg";
  showBreakdown?: boolean;
  className?: string;
}

export function CoherenceMeter({
  score,
  label = "Coherence Factor",
  size = "md",
  showBreakdown = false,
  className,
}: CoherenceMeterProps) {
  // Determine color based on score
  const getColor = (s: number) => {
    if (s >= 80) return "text-emerald-500 bg-emerald-500";
    if (s >= 60) return "text-amber-500 bg-amber-500";
    return "text-rose-500 bg-rose-500";
  };

  const colorClass = getColor(score);
  
  const sizeClasses = {
    sm: "w-16 h-16 text-xs",
    md: "w-32 h-32 text-sm",
    lg: "w-48 h-48 text-base",
  };

  const strokeWidth = size === "sm" ? 4 : size === "md" ? 8 : 12;
  const radius = size === "sm" ? 28 : size === "md" ? 56 : 84;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (score / 100) * circumference;

  return (
    <div className={cn("flex flex-col items-center gap-4", className)}>
      <div className="relative flex items-center justify-center">
        {/* SVG Gauge */}
        <svg
          className={cn("transform -rotate-90", sizeClasses[size].split(" ")[0], sizeClasses[size].split(" ")[1])}
          viewBox={size === "sm" ? "0 0 64 64" : size === "md" ? "0 0 128 128" : "0 0 192 192"}
        >
          {/* Background Circle */}
          <circle
            cx="50%"
            cy="50%"
            r={radius}
            fill="none"
            stroke="currentColor"
            strokeWidth={strokeWidth}
            className="text-muted"
          />
          {/* Progress Circle */}
          <motion.circle
            initial={{ strokeDashoffset: circumference }}
            animate={{ strokeDashoffset: offset }}
            transition={{ duration: 1.5, ease: "easeOut" }}
            cx="50%"
            cy="50%"
            r={radius}
            fill="none"
            stroke="currentColor"
            strokeWidth={strokeWidth}
            strokeDasharray={circumference}
            strokeLinecap="round"
            className={colorClass.split(" ")[0]}
          />
        </svg>

        {/* Score Text */}
        <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
          <motion.span
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
            className={cn("font-serif font-bold text-foreground", 
              size === "sm" ? "text-lg" : size === "md" ? "text-3xl" : "text-5xl"
            )}
          >
            {score}
          </motion.span>
          {size !== "sm" && (
            <span className="text-muted-foreground text-xs uppercase tracking-wider font-semibold mt-1">
              / 100
            </span>
          )}
        </div>
      </div>

      {label && <h3 className="font-serif font-medium text-foreground text-lg">{label}</h3>}

      {showBreakdown && (
        <div className="w-full grid grid-cols-2 gap-4 mt-2">
          <div className="p-3 bg-muted/50 rounded-lg border border-border">
            <div className="text-xs uppercase tracking-wider text-muted-foreground mb-1">UTDGS (Defense)</div>
            <div className="flex items-center gap-2">
              <div className="h-2 flex-1 bg-muted rounded-full overflow-hidden">
                <motion.div 
                  initial={{ width: 0 }}
                  animate={{ width: "49.7%" }}
                  className="h-full bg-slate-500"
                />
              </div>
              <span className="font-mono text-sm font-bold">49.7</span>
            </div>
          </div>
          <div className="p-3 bg-muted/50 rounded-lg border border-border">
            <div className="text-xs uppercase tracking-wider text-muted-foreground mb-1">Fruits (Health)</div>
            <div className="flex items-center gap-2">
              <div className="h-2 flex-1 bg-muted rounded-full overflow-hidden">
                <motion.div 
                  initial={{ width: 0 }}
                  animate={{ width: "41.6%" }} // 5/12 normalized roughly
                  className="h-full bg-amber-500"
                />
              </div>
              <span className="font-mono text-sm font-bold">5.0</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
