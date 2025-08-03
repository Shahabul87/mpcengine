import { getRequestConfig } from 'next-intl/server';
import { defaultLocale } from './config';

export default getRequestConfig(async ({ locale }) => {
  // Always use English since we only support English now
  return {
    locale: defaultLocale,
    messages: (await import('../messages/en.json')).default
  };
});