import React, { useState } from 'react';
import {
  Palette,
  Check,
  Eye,
  Sun,
  Moon,
  ArrowUpRight,
  TrendingUp,
} from 'lucide-react';
import { UI_THEMES, getThemeById } from '../../constants/themes';
import type { UIThemeId } from '../../types/theme';

interface ThemeSelectorProps {
  selectedThemeId: string;
  onSelectTheme: (themeId: UIThemeId) => void;
  showPreview?: boolean;
}

export const ThemeSelector: React.FC<ThemeSelectorProps> = ({
  selectedThemeId,
  onSelectTheme,
  showPreview = true,
}) => {
  const [filterMode, setFilterMode] = useState<'all' | 'dark' | 'light'>('all');

  const selectedTheme = getThemeById(selectedThemeId);

  const filteredThemes = UI_THEMES.filter((theme) => {
    if (filterMode === 'dark') return theme.mode === 'dark';
    if (filterMode === 'light') return theme.mode === 'light';
    return true;
  });

  return (
    <div className="space-y-6">
      {/* Header & Filter Tabs */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div>
          <div className="flex items-center space-x-2">
            <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-indigo-50 text-indigo-600 border border-indigo-200">
              <Palette className="h-4 w-4" />
            </div>
            <h3 className="text-sm font-semibold text-zinc-900">
              Select Visual Design & UI Theme
            </h3>
          </div>
          <p className="text-xs text-zinc-500 mt-1">
            Choose the aesthetic style, color palette, and component design tokens for the synthesized web application.
          </p>
        </div>

        {/* Filter buttons */}
        <div className="inline-flex items-center p-1 rounded-xl bg-zinc-100 border border-zinc-200 text-xs self-start sm:self-auto">
          <button
            type="button"
            onClick={() => setFilterMode('all')}
            className={`px-3 py-1 rounded-lg font-medium transition-colors cursor-pointer ${
              filterMode === 'all'
                ? 'bg-white text-zinc-900 shadow-xs'
                : 'text-zinc-600 hover:text-zinc-900'
            }`}
          >
            All ({UI_THEMES.length})
          </button>
          <button
            type="button"
            onClick={() => setFilterMode('dark')}
            className={`flex items-center space-x-1 px-3 py-1 rounded-lg font-medium transition-colors cursor-pointer ${
              filterMode === 'dark'
                ? 'bg-white text-zinc-900 shadow-xs'
                : 'text-zinc-600 hover:text-zinc-900'
            }`}
          >
            <Moon className="w-3 h-3" />
            <span>Dark ({UI_THEMES.filter((t) => t.mode === 'dark').length})</span>
          </button>
          <button
            type="button"
            onClick={() => setFilterMode('light')}
            className={`flex items-center space-x-1 px-3 py-1 rounded-lg font-medium transition-colors cursor-pointer ${
              filterMode === 'light'
                ? 'bg-white text-zinc-900 shadow-xs'
                : 'text-zinc-600 hover:text-zinc-900'
            }`}
          >
            <Sun className="w-3 h-3" />
            <span>Light ({UI_THEMES.filter((t) => t.mode === 'light').length})</span>
          </button>
        </div>
      </div>

      {/* Theme Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
        {filteredThemes.map((theme) => {
          const isSelected = selectedTheme.id === theme.id;
          return (
            <div
              key={theme.id}
              onClick={() => onSelectTheme(theme.id)}
              className={`group relative rounded-2xl p-4 border transition-all cursor-pointer flex flex-col justify-between text-left ${
                isSelected
                  ? 'border-indigo-600 bg-white ring-2 ring-indigo-500/20 shadow-md'
                  : 'border-zinc-200/90 bg-white hover:border-zinc-300 hover:shadow-xs'
              }`}
            >
              <div>
                {/* Top Row: Mode Badge & Checkmark */}
                <div className="flex items-center justify-between mb-3">
                  <span
                    className={`inline-flex items-center px-2 py-0.5 rounded-md text-[10px] font-semibold uppercase tracking-wider ${
                      theme.mode === 'dark'
                        ? 'bg-zinc-900 text-zinc-200'
                        : 'bg-zinc-100 text-zinc-700'
                    }`}
                  >
                    {theme.mode === 'dark' ? '🌙 Dark' : '☀️ Light'}
                  </span>

                  <div
                    className={`h-5 w-5 rounded-full flex items-center justify-center transition-all ${
                      isSelected
                        ? 'bg-indigo-600 text-white shadow-xs'
                        : 'border border-zinc-200 group-hover:border-zinc-400 bg-zinc-50'
                    }`}
                  >
                    {isSelected && <Check className="h-3 w-3 stroke-[3]" />}
                  </div>
                </div>

                {/* Theme Name & Category */}
                <div className="font-semibold text-sm text-zinc-900 group-hover:text-indigo-600 transition-colors">
                  {theme.name}
                </div>
                <div className="text-[11px] text-zinc-500 font-medium mb-2.5">
                  {theme.category}
                </div>

                {/* Mini Swatches */}
                <div className="flex items-center space-x-1.5 mb-3">
                  <div
                    className="w-5 h-5 rounded-full border border-black/10 shadow-xs"
                    style={{ backgroundColor: theme.palette.primary }}
                    title={`Primary: ${theme.palette.primary}`}
                  />
                  <div
                    className="w-5 h-5 rounded-full border border-black/10 shadow-xs"
                    style={{ backgroundColor: theme.palette.secondary }}
                    title={`Secondary: ${theme.palette.secondary}`}
                  />
                  <div
                    className="w-5 h-5 rounded-full border border-black/10 shadow-xs"
                    style={{ backgroundColor: theme.palette.accent }}
                    title={`Accent: ${theme.palette.accent}`}
                  />
                  <div
                    className="w-5 h-5 rounded-full border border-black/10 shadow-xs"
                    style={{ backgroundColor: theme.palette.background }}
                    title={`Background: ${theme.palette.background}`}
                  />
                </div>

                {/* Description */}
                <p className="text-[11px] text-zinc-600 line-clamp-2 leading-relaxed">
                  {theme.tagline}
                </p>
              </div>

              {/* Tags */}
              <div className="flex flex-wrap gap-1 mt-3.5 pt-3 border-t border-zinc-100">
                {theme.tags.slice(0, 2).map((tag) => (
                  <span
                    key={tag}
                    className="text-[10px] px-1.5 py-0.5 rounded bg-zinc-50 border border-zinc-200/60 text-zinc-600 font-mono"
                  >
                    {tag}
                  </span>
                ))}
              </div>
            </div>
          );
        })}
      </div>

      {/* Live Interactive Preview Sandbox */}
      {showPreview && selectedTheme && (
        <div className="mt-6 rounded-2xl border border-zinc-200/90 bg-zinc-50/80 p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2">
              <Eye className="w-4 h-4 text-zinc-600" />
              <span className="text-xs font-semibold uppercase tracking-wider text-zinc-700">
                Live Interactive Web Theme Preview: {selectedTheme.name}
              </span>
            </div>
            <span
              className="text-[11px] font-mono px-2.5 py-0.5 rounded-full font-semibold border"
              style={{
                backgroundColor: selectedTheme.palette.badgeBg,
                color: selectedTheme.palette.badgeText,
                borderColor: selectedTheme.palette.border,
              }}
            >
              {selectedTheme.vibe}
            </span>
          </div>

          {/* Rendered Mock Web App Shell */}
          <div
            className="rounded-xl border overflow-hidden shadow-lg transition-all duration-300"
            style={{
              backgroundColor: selectedTheme.palette.background,
              borderColor: selectedTheme.palette.border,
              color: selectedTheme.palette.text,
            }}
          >
            {/* Top Navigation Bar */}
            <div
              className="px-4 py-3 border-b flex items-center justify-between gap-4"
              style={{
                borderColor: selectedTheme.palette.border,
                backgroundColor: selectedTheme.palette.surface,
              }}
            >
              <div className="flex items-center space-x-2.5">
                <div
                  className="w-3 h-3 rounded-full"
                  style={{ backgroundColor: selectedTheme.palette.primary }}
                />
                <span className="font-semibold text-xs tracking-tight">
                  {selectedTheme.previewSnippet.title}
                </span>
              </div>

              <div className="flex items-center space-x-2">
                <span
                  className="px-2 py-0.5 rounded text-[10px] font-mono font-bold tracking-wider"
                  style={{
                    backgroundColor: selectedTheme.palette.badgeBg,
                    color: selectedTheme.palette.badgeText,
                  }}
                >
                  {selectedTheme.previewSnippet.badgeLabel}
                </span>
                <button
                  type="button"
                  className="px-3 py-1 rounded-lg text-xs font-semibold shadow-xs flex items-center space-x-1 transition-opacity hover:opacity-90"
                  style={{
                    backgroundColor: selectedTheme.palette.buttonBg,
                    color: selectedTheme.palette.buttonText,
                  }}
                >
                  <span>{selectedTheme.previewSnippet.buttonLabel}</span>
                  <ArrowUpRight className="w-3 h-3" />
                </button>
              </div>
            </div>

            {/* Mock Dashboard Body */}
            <div className="p-4 sm:p-5 space-y-4">
              {/* Metric Card & Activity */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                {/* Metric 1 */}
                <div
                  className="p-3.5 rounded-xl border shadow-xs"
                  style={{
                    backgroundColor: selectedTheme.palette.cardBg,
                    borderColor: selectedTheme.palette.border,
                  }}
                >
                  <div
                    className="text-[11px] font-medium"
                    style={{ color: selectedTheme.palette.textMuted }}
                  >
                    {selectedTheme.previewSnippet.metricLabel}
                  </div>
                  <div className="text-xl font-bold mt-1 tracking-tight">
                    {selectedTheme.previewSnippet.metricValue}
                  </div>
                  <div
                    className="flex items-center space-x-1 text-[11px] font-medium mt-1"
                    style={{ color: selectedTheme.palette.accent }}
                  >
                    <TrendingUp className="w-3 h-3" />
                    <span>{selectedTheme.previewSnippet.metricDelta}</span>
                  </div>
                </div>

                {/* Metric 2 */}
                <div
                  className="p-3.5 rounded-xl border shadow-xs"
                  style={{
                    backgroundColor: selectedTheme.palette.cardBg,
                    borderColor: selectedTheme.palette.border,
                  }}
                >
                  <div
                    className="text-[11px] font-medium"
                    style={{ color: selectedTheme.palette.textMuted }}
                  >
                    System Status
                  </div>
                  <div className="text-xl font-bold mt-1 tracking-tight">
                    Optimal
                  </div>
                  <div
                    className="text-[11px] font-medium mt-1"
                    style={{ color: selectedTheme.palette.textMuted }}
                  >
                    12 Services Operational
                  </div>
                </div>

                {/* Metric 3 */}
                <div
                  className="p-3.5 rounded-xl border shadow-xs flex flex-col justify-between"
                  style={{
                    backgroundColor: selectedTheme.palette.cardBg,
                    borderColor: selectedTheme.palette.border,
                  }}
                >
                  <div>
                    <div
                      className="text-[11px] font-medium"
                      style={{ color: selectedTheme.palette.textMuted }}
                    >
                      Theme Mood
                    </div>
                    <div className="text-xs font-semibold mt-1">
                      {selectedTheme.category}
                    </div>
                  </div>
                  <div className="flex items-center space-x-1.5 mt-2">
                    <span
                      className="w-2 h-2 rounded-full animate-pulse"
                      style={{ backgroundColor: selectedTheme.palette.primary }}
                    />
                    <span
                      className="text-[10px] font-mono"
                      style={{ color: selectedTheme.palette.textMuted }}
                    >
                      Engine Synchronized
                    </span>
                  </div>
                </div>
              </div>

              {/* Sample Data Table Row Preview */}
              <div
                className="rounded-xl border overflow-hidden"
                style={{
                  backgroundColor: selectedTheme.palette.surface,
                  borderColor: selectedTheme.palette.border,
                }}
              >
                <div
                  className="px-3.5 py-2 border-b text-[11px] font-medium flex items-center justify-between"
                  style={{
                    borderColor: selectedTheme.palette.border,
                    color: selectedTheme.palette.textMuted,
                  }}
                >
                  <span>Sample Record Pipeline</span>
                  <span>Domain Schema Preview</span>
                </div>
                <div className="p-3 flex items-center justify-between text-xs">
                  <div className="flex items-center space-x-2.5">
                    <div
                      className="w-2 h-2 rounded-full"
                      style={{ backgroundColor: selectedTheme.palette.accent }}
                    />
                    <div>
                      <div className="font-medium">{selectedTheme.previewSnippet.subtitle}</div>
                      <div
                        className="text-[10px]"
                        style={{ color: selectedTheme.palette.textMuted }}
                      >
                        Generated via BuildMind Synthesis
                      </div>
                    </div>
                  </div>
                  <span
                    className="px-2 py-0.5 rounded text-[10px] font-mono font-bold"
                    style={{
                      backgroundColor: selectedTheme.palette.badgeBg,
                      color: selectedTheme.palette.badgeText,
                    }}
                  >
                    READY FOR CODEGEN
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
