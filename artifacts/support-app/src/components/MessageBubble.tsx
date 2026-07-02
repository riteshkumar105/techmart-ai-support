import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Message } from '../hooks/useChat';
import { AgentBadge } from './AgentBadge';
import { ChevronDown, ChevronRight, Server, User } from 'lucide-react';

interface MessageBubbleProps {
  message: Message;
}

export function MessageBubble({ message }: MessageBubbleProps) {
  const [showSources, setShowSources] = useState(false);
  const isUser = message.role === 'user';

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-6 last:mb-0`}
    >
      {!isUser && (
        <div className="flex-shrink-0 mr-4 mt-1">
          <div className="w-8 h-8 rounded-full bg-secondary flex items-center justify-center border border-border text-primary">
            <Server size={14} />
          </div>
        </div>
      )}
      
      <div className={`flex flex-col ${isUser ? 'items-end' : 'items-start'} max-w-[85%]`}>
        <div
          className={`px-5 py-3.5 relative ${
            isUser
              ? 'bg-primary text-primary-foreground rounded-2xl rounded-tr-sm'
              : 'bg-card border border-border rounded-2xl rounded-tl-sm text-foreground'
          }`}
        >
          <div className="whitespace-pre-wrap leading-relaxed text-[15px]">
            {message.content}
          </div>
        </div>
        
        {!isUser && (message.agents_used && message.agents_used.length > 0 || message.context_chunks && message.context_chunks.length > 0) && (
          <div className="mt-2 flex flex-col gap-2 w-full pl-1">
            {message.agents_used && message.agents_used.length > 0 && (
              <div className="flex flex-wrap gap-1.5 items-center">
                <span className="text-[10px] uppercase tracking-wider text-muted-foreground mr-1">Agent Route:</span>
                {message.agents_used.map((agent, i) => (
                  <AgentBadge key={i} agent={agent} />
                ))}
              </div>
            )}
            
            {message.context_chunks && message.context_chunks.length > 0 && (
              <div className="mt-1">
                <button
                  onClick={() => setShowSources(!showSources)}
                  className="flex items-center text-xs text-muted-foreground hover:text-foreground transition-colors group"
                >
                  {showSources ? (
                    <ChevronDown size={14} className="mr-1 group-hover:text-primary transition-colors" />
                  ) : (
                    <ChevronRight size={14} className="mr-1 group-hover:text-primary transition-colors" />
                  )}
                  View Context Sources ({message.context_chunks.length})
                </button>
                
                <AnimatePresence>
                  {showSources && (
                    <motion.div
                      initial={{ opacity: 0, height: 0 }}
                      animate={{ opacity: 1, height: 'auto' }}
                      exit={{ opacity: 0, height: 0 }}
                      className="overflow-hidden"
                    >
                      <div className="mt-2 space-y-2 border-l-2 border-border/50 pl-3">
                        {message.context_chunks.map((chunk, idx) => (
                          <div key={idx} className="bg-secondary/30 rounded p-2 text-xs font-mono text-muted-foreground break-all">
                            {chunk.source}
                            {chunk.similarity && (
                              <span className="block mt-1 text-[10px] text-muted-foreground/60">
                                Match: {(chunk.similarity * 100).toFixed(1)}%
                              </span>
                            )}
                          </div>
                        ))}
                      </div>
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            )}
          </div>
        )}
        
        {isUser && (
          <div className="mt-1 mr-1 text-[10px] text-muted-foreground">
            Sent
          </div>
        )}
      </div>
      
      {isUser && (
        <div className="flex-shrink-0 ml-4 mt-1">
          <div className="w-8 h-8 rounded-full bg-secondary/50 flex items-center justify-center border border-border text-muted-foreground">
            <User size={14} />
          </div>
        </div>
      )}
    </motion.div>
  );
}
