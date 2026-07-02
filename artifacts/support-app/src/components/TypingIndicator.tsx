import React from 'react';
import { motion } from 'framer-motion';

export function TypingIndicator() {
  const dotVariants = {
    initial: { y: 0 },
    animate: { y: -4 },
  };

  const containerVariants = {
    animate: {
      transition: {
        staggerChildren: 0.15,
      },
    },
  };

  return (
    <div className="flex items-start mb-6 last:mb-0">
      <div className="flex-shrink-0 mr-4 mt-1">
        <div className="w-8 h-8 rounded-full bg-secondary flex items-center justify-center border border-border">
          <div className="w-4 h-4 rounded-sm bg-muted-foreground/30" />
        </div>
      </div>
      <div className="bg-secondary/40 border border-border/50 rounded-2xl rounded-tl-sm px-5 py-4 max-w-[80%] flex items-center h-[52px]">
        <motion.div
          className="flex space-x-1.5"
          variants={containerVariants}
          initial="initial"
          animate="animate"
        >
          <motion.div
            className="w-1.5 h-1.5 bg-muted-foreground rounded-full"
            variants={dotVariants}
            transition={{ duration: 0.5, repeat: Infinity, repeatType: 'reverse' }}
          />
          <motion.div
            className="w-1.5 h-1.5 bg-muted-foreground rounded-full"
            variants={dotVariants}
            transition={{ duration: 0.5, repeat: Infinity, repeatType: 'reverse' }}
          />
          <motion.div
            className="w-1.5 h-1.5 bg-muted-foreground rounded-full"
            variants={dotVariants}
            transition={{ duration: 0.5, repeat: Infinity, repeatType: 'reverse' }}
          />
        </motion.div>
      </div>
    </div>
  );
}
