// ============================================
// QUESTIONS EXPLORER COMPONENT
// ============================================

import { cn } from '@/lib/utils';
import { HelpCircle, ChevronRight, MessageSquare, Search } from 'lucide-react';

interface QuestionsExplorerProps {
  selectedQuestionId: string;
  onSelectQuestion: (id: string) => void;
}

interface Question {
  id: string;
  title: string;
  category: string;
  relatedAxioms: string[];
  preview: string;
}

const questions: Question[] = [
  {
    id: 'Q0',
    title: 'What is the foundation of the Theophysics framework?',
    category: 'Fundamentals',
    relatedAxioms: ['A1.1', 'A1.2', 'A1.3'],
    preview: 'The framework rests on three primitive axioms: Existence, Distinction, and Information Primacy...',
  },
  {
    id: 'Q1',
    title: 'How does information relate to physical reality?',
    category: 'Physics',
    relatedAxioms: ['A1.3', 'D1.2', 'LN1.2'],
    preview: 'Wheeler\'s "it from bit" doctrine suggests physical reality emerges from information...',
  },
  {
    id: 'Q2',
    title: 'What is the holographic principle?',
    category: 'Physics',
    relatedAxioms: ['LN1.3', 'D1.2'],
    preview: 'Information in any region is bounded by its surface area, not volume...',
  },
  {
    id: 'Q3',
    title: 'How do theological concepts map to physics?',
    category: 'Theology',
    relatedAxioms: ['A1.1', 'A1.3', 'LN1.2'],
    preview: 'The Logos concept in John 1:1 maps to information as the fundamental substrate...',
  },
  {
    id: 'Q4',
    title: 'What are the defeat conditions for Information Primacy?',
    category: 'Validation',
    relatedAxioms: ['A1.3'],
    preview: 'The primary defeat condition would be discovery of a sub-bit information unit...',
  },
  {
    id: 'Q5',
    title: 'How is the bit defined formally?',
    category: 'Mathematics',
    relatedAxioms: ['D1.2'],
    preview: 'Bit = minimal unit of distinction (binary choice)...',
  },
  {
    id: 'Q6',
    title: 'What is computational irreducibility?',
    category: 'Computation',
    relatedAxioms: ['LN1.4'],
    preview: 'Some computations require step-by-step evaluation and cannot be shortcut...',
  },
  {
    id: 'Q7',
    title: 'How does consciousness fit into the framework?',
    category: 'Consciousness',
    relatedAxioms: ['A1.1', 'A1.2', 'A1.3'],
    preview: 'Consciousness is mapped as fundamental, suggesting observer participation in reality...',
  },
];

const categories = Array.from(new Set(questions.map(q => q.category)));

export function QuestionsExplorer({ selectedQuestionId, onSelectQuestion }: QuestionsExplorerProps) {
  const selectedQuestion = questions.find(q => q.id === selectedQuestionId);

  return (
    <div className="flex-1 flex bg-background overflow-hidden">
      {/* Questions List */}
      <div className="w-[400px] bg-card border-r border-border flex flex-col">
        {/* Header */}
        <div className="h-14 flex items-center px-4 border-b border-border">
          <div className="flex items-center gap-2">
            <HelpCircle className="w-5 h-5 text-gold" />
            <h2 className="text-sm font-semibold text-foreground">Questions Explorer</h2>
          </div>
        </div>

        {/* Search */}
        <div className="p-4 border-b border-border">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
            <input
              type="text"
              placeholder="Search questions..."
              className="w-full pl-9 pr-4 py-2 bg-muted border border-border text-sm text-foreground placeholder:text-muted-foreground focus:outline-none focus:border-gold/50"
            />
          </div>
        </div>

        {/* Questions by Category */}
        <div className="flex-1 overflow-y-auto">
          {categories.map((category) => (
            <div key={category} className="border-b border-border last:border-b-0">
              <div className="px-4 py-2 bg-muted/30">
                <span className="text-xs font-semibold text-muted-foreground uppercase tracking-wider">
                  {category}
                </span>
              </div>
              <div>
                {questions
                  .filter(q => q.category === category)
                  .map((question) => {
                    const isSelected = selectedQuestionId === question.id;
                    
                    return (
                      <button
                        key={question.id}
                        onClick={() => onSelectQuestion(question.id)}
                        className={cn(
                          'w-full p-4 text-left transition-colors border-l-2',
                          isSelected
                            ? 'bg-gold/5 border-l-gold'
                            : 'hover:bg-muted/20 border-l-transparent'
                        )}
                      >
                        <h3 className={cn(
                          'text-sm font-medium mb-1',
                          isSelected ? 'text-gold' : 'text-foreground'
                        )}>
                          {question.title}
                        </h3>
                        <p className="text-xs text-muted-foreground line-clamp-2">
                          {question.preview}
                        </p>
                        <div className="flex items-center gap-2 mt-2">
                          {question.relatedAxioms.map((axiomId) => (
                            <span
                              key={axiomId}
                              className="text-xs px-2 py-0.5 bg-muted text-muted-foreground"
                            >
                              {axiomId}
                            </span>
                          ))}
                        </div>
                      </button>
                    );
                  })}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Question Detail */}
      <div className="flex-1 overflow-y-auto p-8">
        {selectedQuestion ? (
          <div className="max-w-2xl">
            <div className="flex items-center gap-2 mb-4">
              <span className="text-xs text-muted-foreground uppercase tracking-wider">
                {selectedQuestion.category}
              </span>
            </div>
            
            <h1 className="text-2xl font-bold text-foreground mb-6">
              {selectedQuestion.title}
            </h1>

            <div className="p-6 bg-card border border-border mb-6">
              <p className="text-foreground leading-relaxed">
                {selectedQuestion.preview}
              </p>
            </div>

            <div className="space-y-4">
              <h2 className="text-sm font-semibold text-muted-foreground uppercase tracking-wider">
                Related Axioms
              </h2>
              <div className="flex flex-wrap gap-2">
                {selectedQuestion.relatedAxioms.map((axiomId) => (
                  <button
                    key={axiomId}
                    className="flex items-center gap-2 px-4 py-2 bg-gold/10 text-gold hover:bg-gold/20 transition-colors"
                  >
                    <span className="text-sm font-medium">{axiomId}</span>
                    <ChevronRight className="w-4 h-4" />
                  </button>
                ))}
              </div>
            </div>

            <div className="mt-8 pt-6 border-t border-border">
              <div className="flex items-center gap-2 text-muted-foreground">
                <MessageSquare className="w-4 h-4" />
                <span className="text-sm">Ask AI about this question</span>
              </div>
            </div>
          </div>
        ) : (
          <div className="h-full flex items-center justify-center">
            <p className="text-muted-foreground">Select a question to view details</p>
          </div>
        )}
      </div>
    </div>
  );
}
