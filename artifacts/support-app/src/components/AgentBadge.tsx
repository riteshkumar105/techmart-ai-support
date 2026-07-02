import React from 'react';

const badgeColors: Record<string, string> = {
  billing: 'bg-[#f59e0b]/20 text-[#fcd34d] border-[#f59e0b]/50',
  technical: 'bg-[#3b82f6]/20 text-[#93c5fd] border-[#3b82f6]/50',
  product: 'bg-[#10b981]/20 text-[#6ee7b7] border-[#10b981]/50',
  complaint: 'bg-[#f43f5e]/20 text-[#fda4af] border-[#f43f5e]/50',
  faq: 'bg-[#8b5cf6]/20 text-[#c4b5fd] border-[#8b5cf6]/50',
  general: 'bg-slate-500/20 text-slate-300 border-slate-500/50',
};

interface AgentBadgeProps {
  agent: string;
}

export function AgentBadge({ agent }: AgentBadgeProps) {
  const normalizedAgent = agent.toLowerCase().trim();
  const colorClass = badgeColors[normalizedAgent] || badgeColors.general;
  
  return (
    <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium border ${colorClass}`}>
      {agent}
    </span>
  );
}
