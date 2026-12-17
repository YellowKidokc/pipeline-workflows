// ============================================
// AI CHAT PANEL COMPONENT
// ============================================

import { useState, useRef, useEffect } from 'react';
import { cn } from '@/lib/utils';
import { Send, X, Bot, User, Sparkles } from 'lucide-react';

interface AIChatPanelProps {
  isOpen: boolean;
  onClose: () => void;
}

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

export function AIChatPanel({ isOpen, onClose }: AIChatPanelProps) {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome',
      role: 'assistant',
      content: 'Welcome to the Theophysics Engine. I can help you explore axioms, explain concepts, or connect ideas across domains. What would you like to know?',
      timestamp: new Date(),
    },
  ]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim()) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: input,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsTyping(true);

    // Simulate AI response
    setTimeout(() => {
      const responses = [
        "That's a fascinating question about the axiom structure. The dependencies show how each principle builds upon previous ones.",
        "From an information-theory perspective, this relates to Shannon entropy and the fundamental limits of information processing.",
        "The physics mapping here connects to quantum mechanics and the observer effect, suggesting consciousness plays a role in reality.",
        "Theological parallels can be drawn to the concept of Logos - the underlying order and rationality of the universe.",
        "This axiom has been validated through multiple lines of evidence, with a high bridge score indicating strong cross-domain support.",
      ];
      
      const randomResponse = responses[Math.floor(Math.random() * responses.length)];
      
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: randomResponse,
        timestamp: new Date(),
      };
      
      setMessages(prev => [...prev, assistantMessage]);
      setIsTyping(false);
    }, 1500);
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  if (!isOpen) return null;

  return (
    <div className="w-[380px] bg-card border-l border-border flex flex-col shrink-0 animate-slide-in-right">
      {/* Header */}
      <div className="h-14 flex items-center justify-between px-4 border-b border-border">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-gold/10 flex items-center justify-center">
            <Sparkles className="w-4 h-4 text-gold" />
          </div>
          <div>
            <h3 className="text-sm font-semibold text-foreground">AI Assistant</h3>
            <span className="text-xs text-muted-foreground">Powered by Theophysics Engine</span>
          </div>
        </div>
        <button
          onClick={onClose}
          className="p-2 text-muted-foreground hover:text-foreground transition-colors"
        >
          <X className="w-4 h-4" />
        </button>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((message) => (
          <div
            key={message.id}
            className={cn(
              'flex gap-3',
              message.role === 'user' ? 'flex-row-reverse' : 'flex-row'
            )}
          >
            <div className={cn(
              'w-8 h-8 flex items-center justify-center shrink-0',
              message.role === 'user' ? 'bg-muted' : 'bg-gold/10'
            )}>
              {message.role === 'user' ? (
                <User className="w-4 h-4 text-muted-foreground" />
              ) : (
                <Bot className="w-4 h-4 text-gold" />
              )}
            </div>
            <div className={cn(
              'flex-1 p-3 text-sm',
              message.role === 'user' 
                ? 'bg-muted text-foreground' 
                : 'bg-gold/5 border border-gold/20 text-foreground'
            )}>
              {message.content}
            </div>
          </div>
        ))}
        
        {isTyping && (
          <div className="flex gap-3">
            <div className="w-8 h-8 bg-gold/10 flex items-center justify-center shrink-0">
              <Bot className="w-4 h-4 text-gold" />
            </div>
            <div className="flex-1 p-3 bg-gold/5 border border-gold/20">
              <div className="flex gap-1">
                <span className="w-2 h-2 bg-gold/50 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                <span className="w-2 h-2 bg-gold/50 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                <span className="w-2 h-2 bg-gold/50 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
              </div>
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="p-4 border-t border-border">
        <div className="flex gap-2">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask about axioms, concepts, or connections..."
            className="flex-1 min-h-[44px] max-h-32 px-3 py-2 bg-muted border border-border rounded-none resize-none text-sm text-foreground placeholder:text-muted-foreground focus:outline-none focus:border-gold/50"
            rows={1}
          />
          <button
            onClick={handleSend}
            disabled={!input.trim() || isTyping}
            className="px-3 py-2 bg-gold/10 text-gold hover:bg-gold/20 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
        <p className="mt-2 text-xs text-muted-foreground text-center">
          AI responses are generated for demonstration
        </p>
      </div>
    </div>
  );
}
