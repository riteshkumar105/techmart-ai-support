import { useState, useCallback, useRef, useEffect } from 'react';
import { api } from '../services/api';
import { useLocation } from 'wouter';

export interface ContextChunk {
  source: string;
  similarity?: number;
}

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  agents_used?: string[];
  intents?: string[];
  context_chunks?: ContextChunk[];
  created_at?: string;
}

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isInitializing, setIsInitializing] = useState(true);
  const [_, setLocation] = useLocation();

  const loadHistory = useCallback(async () => {
    setIsInitializing(true);
    try {
      const history = await api.history();
      
      const formattedHistory = history.map((msg: any) => ({
        ...msg,
        agents_used: typeof msg.agents_used === 'string' ? msg.agents_used.split(',').filter(Boolean) : msg.agents_used,
        intents: typeof msg.intents === 'string' ? msg.intents.split(',').filter(Boolean) : msg.intents,
      }));
      setMessages(formattedHistory);
    } catch (error) {
      console.error(error);
    } finally {
      setIsInitializing(false);
    }
  }, []);

  const sendMessage = useCallback(async (content: string) => {
    if (!content.trim()) return;
    
    const userMessage: Message = {
      id: Math.random().toString(36).substring(7),
      role: 'user',
      content,
      created_at: new Date().toISOString(),
    };
    
    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);
    
    try {
      const res = await api.chat(content);
      const assistantMessage: Message = {
        id: Math.random().toString(36).substring(7),
        role: 'assistant',
        content: res.response,
        agents_used: res.agents_used || [],
        intents: res.intents || [],
        context_chunks: res.context_chunks || [],
        created_at: new Date().toISOString(),
      };
      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error(error);
      const errorMessage: Message = {
        id: Math.random().toString(36).substring(7),
        role: 'assistant',
        content: 'System error: Unable to connect to support network. Please try again later.',
        agents_used: ['general'],
        created_at: new Date().toISOString(),
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  }, []);

  return {
    messages,
    isLoading,
    isInitializing,
    loadHistory,
    sendMessage,
  };
}
