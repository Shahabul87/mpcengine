'use client';

import { useState, useEffect } from 'react';

interface NoSSRProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

/**
 * Prevents server-side rendering of components that may cause hydration mismatches.
 * Only renders children after client-side hydration is complete.
 */
export default function NoSSR({ children, fallback }: NoSSRProps) {
  const [isMounted, setIsMounted] = useState(false);

  useEffect(() => {
    setIsMounted(true);
  }, []);

  if (!isMounted) {
    return fallback ? (fallback as React.ReactElement) : <div suppressHydrationWarning />;
  }

  return <>{children}</>;
}