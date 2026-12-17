// ============================================
// SHELL COMPONENT - Modular 3-Panel Layout
// Reusable architecture for 200+ page projects
// ============================================

import { cn } from '@/lib/utils';
import type { 
  ShellProps, 
  SidebarRendererProps, 
  CenterRendererProps, 
  RightPanelRendererProps,
  Category,
  AudienceTier 
} from '@/types';

// ============================================
// DEFAULT SIDEBAR RENDERER
// ============================================

import { ChevronDown, ChevronRight } from 'lucide-react';

interface DefaultSidebarProps<T> extends SidebarRendererProps<T> {
  title?: string;
  itemCount?: number;
}

export function DefaultSidebarRenderer<T extends { id: string; chainPosition: number }>({
  categories,
  selectedId,
  expandedCategories,
  onSelectItem,
  onToggleCategory,
  title = 'Master Index',
  itemCount,
}: DefaultSidebarProps<T>) {
  return (
    <aside className="w-[280px] bg-card border-r border-border flex flex-col shrink-0 animate-slide-in-left">
      {/* Sidebar Header */}
      <div className="h-10 flex items-center px-4 border-b border-border">
        <span className="text-xs font-medium text-muted-foreground uppercase tracking-wider">
          {title}
        </span>
      </div>

      {/* Categories */}
      <div className="flex-1 overflow-y-auto custom-scrollbar">
        {categories.map((category) => {
          const isExpanded = expandedCategories.includes(category.id);
          
          return (
            <div key={category.id} className="border-b border-border last:border-b-0">
              {/* Category Header */}
              <button
                onClick={() => onToggleCategory(category.id)}
                className="w-full flex items-center justify-between px-4 py-2.5 hover:bg-muted/30 transition-colors duration-150"
              >
                <span className="text-xs font-semibold text-muted-foreground uppercase tracking-wider">
                  {category.name}
                </span>
                {isExpanded ? (
                  <ChevronDown className="w-3.5 h-3.5 text-muted-foreground" />
                ) : (
                  <ChevronRight className="w-3.5 h-3.5 text-muted-foreground" />
                )}
              </button>

              {/* Category Items */}
              {isExpanded && (
                <div className="pb-2">
                  {category.items.map((item) => {
                    const isSelected = selectedId === item.id;
                    
                    return (
                      <button
                        key={item.id}
                        onClick={() => onSelectItem(item.id)}
                        className={cn(
                          'w-full flex items-center gap-3 px-4 py-2 text-left transition-all duration-150',
                          isSelected
                            ? 'bg-gold/10 border-l-2 border-gold'
                            : 'hover:bg-muted/30 border-l-2 border-transparent'
                        )}
                      >
                        {/* Chain Position */}
                        <span className={cn(
                          'text-xs font-mono w-6 text-right',
                          isSelected ? 'text-gold' : 'text-muted-foreground'
                        )}>
                          {String(item.chainPosition).padStart(3, '0')}
                        </span>

                        {/* Item ID & Title */}
                        <div className="flex-1 min-w-0">
                          <div className={cn(
                            'text-sm font-medium truncate',
                            isSelected ? 'text-gold' : 'text-foreground'
                          )}>
                            {item.id} — {item.title}
                          </div>
                        </div>

                        {/* Status Indicator */}
                        <div className={cn(
                          'w-2 h-2 rounded-full shrink-0',
                          item.status === 'validated' && 'bg-emerald-500',
                          item.status === 'draft' && 'bg-amber-500',
                          item.status === 'review' && 'bg-blue-500',
                          item.status === 'critical' && 'bg-red-500'
                        )} />
                      </button>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* Footer */}
      <div className="h-8 flex items-center justify-center border-t border-border">
        <span className="text-xs text-muted-foreground">
          {itemCount ? `${itemCount} Items Loaded` : 'Ready'}
        </span>
      </div>
    </aside>
  );
}

// ============================================
// SHELL COMPONENT
// ============================================

export function Shell<T extends { id: string; chainPosition: number }>({
  data,
  selectedId,
  categories,
  sidebarRenderer,
  centerRenderer,
  rightPanelRenderer,
  expandedCategories,
  onToggleCategory,
  onSelectItem,
  headerContent,
  footerContent,
}: ShellProps<T>) {
  const selectedItem = data.find(item => item.id === selectedId);

  return (
    <div className="h-screen flex flex-col bg-background text-foreground overflow-hidden">
      {/* Optional Header */}
      {headerContent}

      {/* Main Content Area */}
      <div className="flex-1 flex overflow-hidden">
        {/* Left Sidebar */}
        {sidebarRenderer({
          categories,
          selectedId,
          expandedCategories,
          onSelectItem,
          onToggleCategory,
          data,
        })}

        {/* Center Content */}
        {centerRenderer({
          item: selectedItem,
        })}

        {/* Right Context Panel */}
        {rightPanelRenderer({
          item: selectedItem,
          onSelectItem,
        })}
      </div>

      {/* Optional Footer */}
      {footerContent}
    </div>
  );
}

// ============================================
// SHELL WITH AUDIENCE TIER SUPPORT
// ============================================

interface ShellWithAudienceProps<T> extends Omit<ShellProps<T>, 'centerRenderer'> {
  centerRenderer: (props: CenterRendererProps<T> & { 
    audienceTier: AudienceTier; 
    onAudienceChange: (tier: AudienceTier) => void;
  }) => React.ReactNode;
  defaultAudienceTier?: AudienceTier;
}

export function ShellWithAudience<T extends { id: string; chainPosition: number }>({
  centerRenderer,
  defaultAudienceTier = 'everyone',
  ...shellProps
}: ShellWithAudienceProps<T>) {
  const [audienceTier, setAudienceTier] = useState<AudienceTier>(defaultAudienceTier);

  const wrappedCenterRenderer = (props: CenterRendererProps<T>) => {
    return centerRenderer({
      ...props,
      audienceTier,
      onAudienceChange: setAudienceTier,
    });
  };

  return (
    <Shell
      {...shellProps}
      centerRenderer={wrappedCenterRenderer}
    />
  );
}

// ============================================
// HOOKS FOR SHELL STATE MANAGEMENT
// ============================================

import { useState, useCallback } from 'react';

export interface UseShellStateOptions {
  defaultSelectedId?: string;
  defaultExpandedCategories?: string[];
  defaultAudienceTier?: AudienceTier;
}

export interface UseShellStateReturn<T> {
  selectedId: string;
  setSelectedId: (id: string) => void;
  expandedCategories: string[];
  toggleCategory: (id: string) => void;
  audienceTier: AudienceTier;
  setAudienceTier: (tier: AudienceTier) => void;
  shellProps: Pick<ShellProps<T>, 'selectedId' | 'expandedCategories' | 'onToggleCategory' | 'onSelectItem'>;
}

export function useShellState<T extends { id: string }>({
  defaultSelectedId = '',
  defaultExpandedCategories = [],
  defaultAudienceTier = 'everyone',
}: UseShellStateOptions = {}): UseShellStateReturn<T> {
  const [selectedId, setSelectedId] = useState(defaultSelectedId);
  const [expandedCategories, setExpandedCategories] = useState(defaultExpandedCategories);
  const [audienceTier, setAudienceTier] = useState<AudienceTier>(defaultAudienceTier);

  const toggleCategory = useCallback((categoryId: string) => {
    setExpandedCategories(prev =>
      prev.includes(categoryId)
        ? prev.filter(id => id !== categoryId)
        : [...prev, categoryId]
    );
  }, []);

  return {
    selectedId,
    setSelectedId,
    expandedCategories,
    toggleCategory,
    audienceTier,
    setAudienceTier,
    shellProps: {
      selectedId,
      expandedCategories,
      onToggleCategory: toggleCategory,
      onSelectItem: setSelectedId,
    },
  };
}

// ============================================
// PROJECT TEMPLATE FACTORY
// ============================================

export interface ProjectTemplateConfig<T> {
  id: string;
  name: string;
  data: T[];
  categories: Category[];
  defaultSelectedId: string;
  defaultExpandedCategories: string[];
  sidebarRenderer?: (props: SidebarRendererProps<T>) => React.ReactNode;
  centerRenderer: (props: CenterRendererProps<T>) => React.ReactNode;
  rightPanelRenderer: (props: RightPanelRendererProps<T>) => React.ReactNode;
  headerContent?: React.ReactNode;
  footerContent?: React.ReactNode;
}

export function createProjectShell<T extends { id: string; chainPosition: number }>(
  config: ProjectTemplateConfig<T>
) {
  return function ProjectShell() {
    const shellState = useShellState<T>({
      defaultSelectedId: config.defaultSelectedId,
      defaultExpandedCategories: config.defaultExpandedCategories,
    });

    return (
      <Shell
        data={config.data}
        selectedId={shellState.selectedId}
        categories={config.categories}
        expandedCategories={shellState.expandedCategories}
        onToggleCategory={shellState.toggleCategory}
        onSelectItem={shellState.setSelectedId}
        sidebarRenderer={config.sidebarRenderer || DefaultSidebarRenderer}
        centerRenderer={config.centerRenderer}
        rightPanelRenderer={config.rightPanelRenderer}
        headerContent={config.headerContent}
        footerContent={config.footerContent}
      />
    );
  };
}
