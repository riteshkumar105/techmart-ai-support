import React from 'react';
import { Link } from 'wouter';
import { ShieldAlert } from 'lucide-react';

export default function NotFound() {
  return (
    <div className="min-h-screen bg-background flex flex-col items-center justify-center p-4">
      <div className="max-w-md w-full text-center">
        <div className="w-16 h-16 bg-destructive/10 border border-destructive/30 rounded-xl flex items-center justify-center mx-auto mb-6">
          <ShieldAlert className="w-8 h-8 text-destructive" />
        </div>
        <h1 className="text-4xl font-bold tracking-tight mb-2">404</h1>
        <h2 className="text-xl font-medium text-foreground mb-6">Sector Not Found</h2>
        <p className="text-muted-foreground mb-8">
          The terminal directory you are trying to access does not exist or has been moved to a restricted clearance level.
        </p>
        <Link 
          href="/chat"
          className="inline-flex items-center justify-center px-4 py-2 bg-primary text-primary-foreground font-medium rounded-md hover:bg-primary/90 transition-colors"
        >
          Return to Support Desk
        </Link>
      </div>
    </div>
  );
}
