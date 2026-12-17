// ============================================
// HEADER COMPONENT
// ============================================

import { cn } from '@/lib/utils';
import type { ViewMode } from '@/types';
import { 
  BookOpen, 
  HelpCircle, 
  Share2, 
  MessageSquare,
  Network
} from 'lucide-react';

interface HeaderProps {
  viewMode: ViewMode;
  onViewModeChange: (mode: ViewMode) => void;
  onToggleAIChat: () => void;
  isAIChatOpen: boolean;
  onToggleGraph?: () => void;
  className?: string;
}

export function Header({ 
  viewMode, 
  onViewModeChange, 
  onToggleAIChat, 
  isAIChatOpen,
  onToggleGraph,
  className 
}: HeaderProps) {
  return (
    <header className={cn(
      'h-14 bg-card border-b border-border flex items-center justify-between px-4 shrink-0',
      className
    )}>
      {/* Left Section */}
      <div className="flex items-center gap-4">
        {/* Logo */}
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-gold/10 flex items-center justify-center">
            <span className="text-gold font-serif font-bold text-lg">Φ</span>
          </div>
          <div>
            <h1 className="text-sm font-semibold text-foreground leading-tight">
              Theophysics
            </h1>
            <span className="text-xs text-muted-foreground">Engine v2</span>
          </div>
        </div>

        {/* Navigation */}
        <nav className="hidden md:flex items-center gap-1 ml-4">
          <NavButton
            active={viewMode === 'axioms'}
            onClick={() => onViewModeChange('axioms')}
            icon={<BookOpen className="w-4 h-4" />}
            label="Axioms"
          />
          <NavButton
            active={viewMode === 'questions'}
            onClick={() => onViewModeChange('questions')}
            icon={<HelpCircle className="w-4 h-4" />}
            label="Questions"
          />
          <NavButton
            active={viewMode === 'graph'}
            onClick={() => onToggleGraph?.()}
            icon={<Network className="w-4 h-4" />}
            label="Graph"
          />
        </nav>
      </div>

      {/* Right Section */}
      <div className="flex items-center gap-2">
        <button
          onClick={onToggleAIChat}
          className={cn(
            'flex items-center gap-2 px-3 py-1.5 text-sm font-medium transition-colors',
            isAIChatOpen 
              ? 'bg-gold/10 text-gold' 
              : 'text-muted-foreground hover:text-foreground'
          )}
        >
          <MessageSquare className="w-4 h-4" />
          <span className="hidden sm:inline">AI Chat</span>
        </button>

        <div className="w-px h-6 bg-border mx-1" />

        <button className="p-2 text-muted-foreground hover:text-foreground transition-colors">
          <Share2 className="w-4 h-4" />
        </button>
      </div>
    </header>
  );
}

// ============================================
// NAV BUTTON COMPONENT
// ============================================

interface NavButtonProps {
  active: boolean;
  onClick: () => void;
  icon: React.ReactNode;
  label: string;
}

function NavButton({ active, onClick, icon, label }: NavButtonProps) {
  return (
    <button
      onClick={onClick}
      className={cn(
        'flex items-center gap-2 px-3 py-1.5 text-sm font-medium transition-colors',
        active 
          ? 'text-gold bg-gold/10' 
          : 'text-muted-foreground hover:text-foreground hover:bg-muted/50'
      )}
    >
      {icon}
      <span>{label}</span>
    </button>
  );
}
