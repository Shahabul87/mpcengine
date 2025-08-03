export const locales = ['en'] as const;
export const defaultLocale = 'en' as const;

export type Locale = (typeof locales)[number];

export const pathnames = {
  '/': '/',
  '/physics': '/physics',
  '/chemistry': '/chemistry',
  '/statistics': '/statistics',
  '/calculus': '/calculus',
  '/fourier': '/fourier',
  '/mathematics': '/mathematics',
  '/linear-algebra': '/linear-algebra',
  '/animations': '/animations',
  '/visualizations': '/visualizations'
};

export const localeNames = {
  en: 'English'
} as const;

export const localeFlags = {
  en: '🇺🇸'
} as const;