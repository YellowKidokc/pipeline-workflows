// ============================================
// THEOPHYSICS ENGINE v2 - MAIN APP
// Modular Axiom Platform with Audience Tiers
// ============================================

import { useState } from 'react';
import type { ViewMode, AudienceTier } from '@/types';

// Components
import { Header } from '@/components/Header';
import { LeftSidebar } from '@/components/LeftSidebar';
import { RightContextPanel } from '@/components/RightContextPanel';
import { QuestionsExplorer } from '@/components/QuestionsExplorer';
import { AIChatPanel } from '@/components/AIChatPanel';
import { WelcomePage } from '@/components/WelcomePage';
import { AudienceRouter } from '@/components/AudienceRouter';
import { KnowledgeGraphPage } from '@/components/KnowledgeGraph';

// Data
import { knowledgeGraphData, getAxiomById } from '@/data/axioms';

function App() {
  // View state
  const [viewMode, setViewMode] = useState<ViewMode>('axioms');
  const [showGraph, setShowGraph] = useState(false);
  
  // Axiom selection state
  const [selectedAxiomId, setSelectedAxiomId] = useState<string>('D1.2');
  const [expandedCategories, setExpandedCategories] = useState<string[]>(['axioms', 'definitions', 'lemmas']);
  
  // Question selection state
  const [selectedQuestionId, setSelectedQuestionId] = useState<string>('Q0');
  
  // UI state
  const [isAIChatOpen, setIsAIChatOpen] = useState(false);
  
  // Welcome page & audience tier state
  const [hasEnteredAxiom, setHasEnteredAxiom] = useState(false);
  const [audienceTier, setAudienceTier] = useState<AudienceTier>('everyone');

  const selectedAxiom = getAxiomById(selectedAxiomId);

  const toggleCategory = (categoryId: string) => {
    setExpandedCategories(prev =>
      prev.includes(categoryId)
        ? prev.filter(id => id !== categoryId)
        : [...prev, categoryId]
    );
  };

  const handleSelectAxiom = (id: string) => {
    setSelectedAxiomId(id);
    setHasEnteredAxiom(false); // Reset to welcome page for new axiom
    setViewMode('axioms');
  };

  const handleEnterAxiom = (tier: AudienceTier) => {
    setAudienceTier(tier);
    setHasEnteredAxiom(true);
  };

  const handleNodeClickFromGraph = (nodeId: string) => {
    setSelectedAxiomId(nodeId);
    setShowGraph(false);
    setHasEnteredAxiom(false);
  };

  return (
    <div className="h-screen flex flex-col bg-background text-foreground overflow-hidden">
      {/* Header */}
      <Header 
        viewMode={viewMode} 
        onViewModeChange={setViewMode}
        onToggleAIChat={() => setIsAIChatOpen(!isAIChatOpen)}
        isAIChatOpen={isAIChatOpen}
        onToggleGraph={() => setShowGraph(true)}
      />

      {/* Main Content Area */}
      <div className="flex-1 flex overflow-hidden">
        {viewMode === 'axioms' ? (
          <>
            {/* Left Sidebar */}
            <LeftSidebar
              selectedAxiomId={selectedAxiomId}
              onSelectAxiom={handleSelectAxiom}
              expandedCategories={expandedCategories}
              onToggleCategory={toggleCategory}
              onOpenGraph={() => setShowGraph(true)}
            />

            {/* Center Content - Welcome Page or Audience Router */}
            {!hasEnteredAxiom ? (
              <WelcomePage
                axiom={selectedAxiom}
                onEnterDetails={handleEnterAxiom}
                totalAxioms={188}
              />
            ) : (
              <AudienceRouter
                axiom={selectedAxiom}
                tier={audienceTier}
                onTierChange={setAudienceTier}
              />
            )}

            {/* Right Context Panel */}
            <RightContextPanel 
              axiom={selectedAxiom} 
              onSelectAxiom={handleSelectAxiom} 
            />
          </>
        ) : (
          <QuestionsExplorer
            selectedQuestionId={selectedQuestionId}
            onSelectQuestion={setSelectedQuestionId}
          />
        )}

        {/* AI Chat Panel */}
        <AIChatPanel isOpen={isAIChatOpen} onClose={() => setIsAIChatOpen(false)} />
      </div>

      {/* Full-Screen Knowledge Graph */}
      {showGraph && (
        <KnowledgeGraphPage
          data={knowledgeGraphData}
          selectedNodeId={selectedAxiomId}
          onNodeClick={handleNodeClickFromGraph}
          onClose={() => setShowGraph(false)}
        />
      )}
    </div>
  );
}

export default App;
