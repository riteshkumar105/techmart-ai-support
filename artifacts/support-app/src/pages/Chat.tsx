import React, { useEffect, useRef, useState } from 'react';
import { useLocation } from 'wouter';
import { useChat } from '../hooks/useChat';
import { clearAuth, getToken, getUser } from '../services/api';
import { MessageBubble } from '../components/MessageBubble';
import { TypingIndicator } from '../components/TypingIndicator';
import { Send, LogOut, ShieldAlert, Cpu } from 'lucide-react';

export default function Chat() {
  const [_, setLocation] = useLocation();
  const { messages, isLoading, isInitializing, loadHistory, sendMessage } = useChat();
  const [inputValue, setInputValue] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const user = getUser();
  
  useEffect(() => {
    if (!getToken()) {
      setLocation('/login');
      return;
    }
    loadHistory();
  }, [setLocation, loadHistory]);
  
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isLoading]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;
    sendMessage(inputValue);
    setInputValue('');
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const handleLogout = () => {
    clearAuth();
    setLocation('/login');
  };

  if (isInitializing) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center flex-col">
        <Cpu className="w-12 h-12 text-primary animate-pulse mb-4" />
        <div className="text-muted-foreground text-sm tracking-widest uppercase font-mono">Initializing Comm Link...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background flex flex-col items-center">
      <div className="w-full max-w-4xl flex-1 flex flex-col h-screen max-h-screen">
        
        {/* Header */}
        <header className="flex-shrink-0 h-16 border-b border-border bg-card/50 backdrop-blur flex items-center justify-between px-6 z-10 sticky top-0">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-primary/20 rounded flex items-center justify-center border border-primary/30">
              <ShieldAlert className="w-4 h-4 text-primary" />
            </div>
            <div>
              <h1 className="font-semibold text-[15px] tracking-tight">TechMart Support Desk</h1>
              <div className="text-[11px] text-muted-foreground uppercase tracking-widest font-mono flex items-center gap-2">
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
                Secure Comm Link Active
              </div>
            </div>
          </div>
          
          <div className="flex items-center gap-4">
            <div className="text-xs text-muted-foreground hidden sm:block">
              {user?.email}
            </div>
            <button 
              onClick={handleLogout}
              className="p-2 text-muted-foreground hover:text-destructive transition-colors rounded-md hover:bg-secondary/50"
              title="End Session"
            >
              <LogOut size={16} />
            </button>
          </div>
        </header>
        
        {/* Messages Area */}
        <div className="flex-1 overflow-y-auto custom-scrollbar p-6 bg-background/50">
          {messages.length === 0 ? (
            <div className="h-full flex flex-col items-center justify-center text-center opacity-50">
              <Cpu size={48} className="text-muted-foreground mb-4 opacity-50" />
              <h2 className="text-lg font-medium text-foreground mb-2">Support Network Online</h2>
              <p className="text-sm text-muted-foreground max-w-md">
                Please describe your issue with your TechMart device or service. Our specialized agent network will analyze and route your request.
              </p>
            </div>
          ) : (
            <div className="space-y-6">
              {messages.map((msg) => (
                <MessageBubble key={msg.id} message={msg} />
              ))}
              {isLoading && <TypingIndicator />}
              <div ref={messagesEndRef} className="h-1" />
            </div>
          )}
        </div>
        
        {/* Input Area */}
        <div className="flex-shrink-0 p-4 bg-background border-t border-border">
          <form 
            onSubmit={handleSubmit}
            className="relative flex items-end gap-2 bg-card border border-border rounded-xl focus-within:border-primary focus-within:ring-1 focus-within:ring-primary/50 transition-all p-2"
          >
            <textarea
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Describe your issue..."
              className="flex-1 max-h-32 min-h-[44px] bg-transparent border-0 focus:ring-0 resize-none p-3 text-[15px] custom-scrollbar"
              rows={inputValue.split('\n').length > 1 ? Math.min(4, inputValue.split('\n').length) : 1}
            />
            <button
              type="submit"
              disabled={!inputValue.trim() || isLoading}
              className="flex-shrink-0 p-3 bg-primary text-primary-foreground rounded-lg disabled:opacity-50 disabled:cursor-not-allowed hover:bg-primary/90 transition-colors h-11 w-11 flex items-center justify-center"
            >
              <Send size={18} className={inputValue.trim() && !isLoading ? 'transform translate-x-0.5 -translate-y-0.5' : ''} />
            </button>
          </form>
          <div className="text-center mt-2 text-[10px] text-muted-foreground/60 font-mono">
            PRESS ENTER TO SEND &bull; SHIFT+ENTER FOR NEWLINE
          </div>
        </div>
        
      </div>
    </div>
  );
}
