export type UIThemeId =
  | 'obsidian-dark'
  | 'nordic-light'
  | 'cyberpunk-neon'
  | 'sunset-coral'
  | 'deep-ocean'
  | 'luxury-gold'
  | 'retro-terminal'
  | 'pastel-rose';

export type ThemeMode = 'dark' | 'light' | 'glass';

export interface ThemeColorPalette {
  primary: string;
  secondary: string;
  accent: string;
  background: string;
  surface: string;
  text: string;
  textMuted: string;
  border: string;
  glow: string;
  cardBg: string;
  buttonBg: string;
  buttonText: string;
  badgeBg: string;
  badgeText: string;
  badgeBorder?: string;
}

export interface UITheme {
  id: UIThemeId;
  name: string;
  category: string;
  tagline: string;
  description: string;
  mode: ThemeMode;
  palette: ThemeColorPalette;
  tags: string[];
  vibe: string;
  previewSnippet: {
    title: string;
    subtitle: string;
    metricLabel: string;
    metricValue: string;
    metricDelta: string;
    badgeLabel: string;
    buttonLabel: string;
  };
}
