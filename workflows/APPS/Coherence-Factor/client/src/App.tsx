import { Switch, Route } from "wouter";
import { queryClient } from "./lib/queryClient";
import { QueryClientProvider } from "@tanstack/react-query";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import NotFound from "@/pages/not-found";
import Home from "@/pages/Home";
import Narratives from "@/pages/Narratives";
import Analysis from "@/pages/Analysis";
import Amish from "@/pages/Amish";

function Router() {
  return (
    <Switch>
      <Route path="/" component={Home} />
      <Route path="/narratives" component={Narratives} />
      <Route path="/analysis" component={Analysis} />
      <Route path="/amish" component={Amish} />
      <Route component={NotFound} />
    </Switch>
  );
}

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <TooltipProvider>
        <Toaster />
        <Router />
      </TooltipProvider>
    </QueryClientProvider>
  );
}

export default App;
