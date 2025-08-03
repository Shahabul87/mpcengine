'use client';

import { useLocale, useTranslations } from 'next-intl';
import { usePathname, useRouter } from '@/i18n/navigation';
import { locales, type Locale } from '@/i18n/config';
import { useState } from 'react';

export default function DebugLanguagePage() {
  const t = useTranslations();
  const locale = useLocale();
  const pathname = usePathname();
  const router = useRouter();
  const [debugInfo, setDebugInfo] = useState<string[]>([]);

  const addDebugInfo = (info: string) => {
    setDebugInfo(prev => [...prev, `${new Date().toLocaleTimeString()}: ${info}`]);
  };

  const testLocaleChange = (newLocale: Locale) => {
    addDebugInfo(`Attempting to switch from ${locale} to ${newLocale}`);
    addDebugInfo(`Current pathname: ${pathname}`);
    
    try {
      router.replace(pathname, { locale: newLocale });
      addDebugInfo(`Router.replace called successfully`);
    } catch (error) {
      addDebugInfo(`Error during locale switch: ${error}`);
    }
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-6">Language Debug Page</h1>
      
      <div className="bg-gray-100 dark:bg-gray-800 p-4 rounded-lg mb-6">
        <h2 className="text-xl font-semibold mb-4">Current State</h2>
        <ul className="space-y-2">
          <li><strong>Current Locale:</strong> {locale}</li>
          <li><strong>Current Pathname:</strong> {pathname}</li>
          <li><strong>Available Locales:</strong> {locales.join(', ')}</li>
          <li><strong>Sample Translation:</strong> {t('navigation.home')}</li>
        </ul>
      </div>

      <div className="mb-6">
        <h2 className="text-xl font-semibold mb-4">Test Language Switching</h2>
        <div className="flex gap-4">
          {locales.map((testLocale) => (
            <button
              key={testLocale}
              onClick={() => testLocaleChange(testLocale)}
              disabled={testLocale === locale}
              className={`px-4 py-2 rounded-md ${
                testLocale === locale 
                  ? 'bg-gray-300 cursor-not-allowed' 
                  : 'bg-blue-500 hover:bg-blue-600 text-white'
              }`}
            >
              Switch to {testLocale}
            </button>
          ))}
        </div>
      </div>

      <div className="bg-gray-100 dark:bg-gray-800 p-4 rounded-lg">
        <h2 className="text-xl font-semibold mb-4">Debug Log</h2>
        <div className="h-64 overflow-y-auto bg-black text-green-400 p-2 rounded font-mono text-sm">
          {debugInfo.length === 0 ? (
            <div>No debug info yet. Try switching languages above.</div>
          ) : (
            debugInfo.map((info, index) => (
              <div key={index}>{info}</div>
            ))
          )}
        </div>
        <button
          onClick={() => setDebugInfo([])}
          className="mt-2 px-3 py-1 bg-red-500 text-white rounded text-sm"
        >
          Clear Log
        </button>
      </div>
    </div>
  );
}