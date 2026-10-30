import React, { useState, useMemo } from 'react';
import type { Project } from '../../types/project';
import type { UITheme } from '../../types/theme';
import type { GeneratedFile } from '../../types/workspace';
import {
  Laptop,
  Tablet,
  Smartphone,
  RotateCw,
  Search,
  Plus,
  Trash2,
  Sparkles,
  Layers,
  Zap,
} from 'lucide-react';

interface LiveProjectPreviewProps {
  project: Project;
  theme: UITheme;
  files: GeneratedFile[];
}

interface DemoItem {
  id: string;
  title: string;
  category: string;
  status: 'Completed' | 'In Progress' | 'Pending';
  metric: string;
  date: string;
}

export const LiveProjectPreview: React.FC<LiveProjectPreviewProps> = ({
  project,
  theme,
  files,
}) => {
  const [viewport, setViewport] = useState<'desktop' | 'tablet' | 'mobile'>('desktop');
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState<'all' | 'Completed' | 'In Progress' | 'Pending'>('all');
  const [isAddModalOpen, setIsAddModalOpen] = useState(false);
  const [newTitle, setNewTitle] = useState('');
  const [newCategory, setNewCategory] = useState('Core Feature');
  const [key, setKey] = useState(0); // for reload simulation

  const palette = theme.palette;
  const isDark = theme.mode === 'dark';
  const isMono = theme.id === 'retro-terminal';

  // Seed domain-specific interactive items
  const [items, setItems] = useState<DemoItem[]>([
    {
      id: 'REC-01',
      title: `${project.name} Production Pipeline`,
      category: 'Architecture',
      status: 'Completed',
      metric: '99.9% Uptime',
      date: 'Just now',
    },
    {
      id: 'REC-02',
      title: 'Decoupled API Gateway & Fast Routing',
      category: 'Backend Engine',
      status: 'In Progress',
      metric: '4.2ms Latency',
      date: '10 mins ago',
    },
    {
      id: 'REC-03',
      title: 'Relational Database Schema & Migrations',
      category: 'Persistence',
      status: 'Completed',
      metric: 'ACID Verified',
      date: '1 hour ago',
    },
    {
      id: 'REC-04',
      title: 'Automated Client State Synchronization',
      category: 'Client UI',
      status: 'Pending',
      metric: 'Syncing',
      date: '2 hours ago',
    },
  ]);

  const filteredItems = useMemo(() => {
    return items.filter((item) => {
      const matchSearch =
        item.title.toLowerCase().includes(search.toLowerCase()) ||
        item.category.toLowerCase().includes(search.toLowerCase());
      const matchFilter = filter === 'all' || item.status === filter;
      return matchSearch && matchFilter;
    });
  }, [items, search, filter]);

  const handleAddItem = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim()) return;

    const newItem: DemoItem = {
      id: `REC-0${items.length + 1}`,
      title: newTitle.trim(),
      category: newCategory,
      status: 'In Progress',
      metric: 'Active',
      date: 'Just now',
    };

    setItems([newItem, ...items]);
    setNewTitle('');
    setIsAddModalOpen(false);
  };

  const handleDeleteItem = (id: string) => {
    setItems((prev) => prev.filter((i) => i.id !== id));
  };

  const handleToggleStatus = (id: string) => {
    setItems((prev) =>
      prev.map((i) => {
        if (i.id === id) {
          const nextStatus =
            i.status === 'Completed'
              ? 'Pending'
              : i.status === 'Pending'
              ? 'In Progress'
              : 'Completed';
          return { ...i, status: nextStatus };
        }
        return i;
      })
    );
  };

  const viewportWidthClass = {
    desktop: 'w-full',
    tablet: 'max-w-[768px]',
    mobile: 'max-w-[390px]',
  }[viewport];

  return (
    <div className="flex flex-col h-full bg-[#18181B] rounded-2xl overflow-hidden border border-[#27272A] shadow-2xl">
      {/* Browser Chrome Simulation Header */}
      <div className="bg-[#202023] px-4 py-2.5 border-b border-[#2E2E32] flex flex-wrap items-center justify-between gap-3 text-xs font-sans">
        {/* Window Dots & Reload */}
        <div className="flex items-center space-x-2">
          <div className="flex space-x-1.5">
            <span className="w-3 h-3 rounded-full bg-[#FF5F56] border border-[#E0443E]/50 inline-block" />
            <span className="w-3 h-3 rounded-full bg-[#FFBD2E] border border-[#DEA123]/50 inline-block" />
            <span className="w-3 h-3 rounded-full bg-[#27C93F] border border-[#1AAB29]/50 inline-block" />
          </div>

          <button
            onClick={() => setKey((k) => k + 1)}
            title="Reload Preview"
            className="p-1 rounded-md text-zinc-400 hover:text-white hover:bg-zinc-800 transition-colors ml-2 cursor-pointer"
          >
            <RotateCw className="w-3.5 h-3.5" />
          </button>
        </div>

        {/* Browser URL Bar */}
        <div className="flex-1 max-w-md mx-auto hidden sm:flex items-center bg-[#121214] border border-[#2B2B2F] rounded-lg px-3 py-1 text-[11px] text-zinc-300 font-mono">
          <span className="text-emerald-400 mr-1.5">🔒</span>
          <span className="truncate">http://localhost:5173/</span>
          <span className="ml-auto text-[10px] text-zinc-500">React + Vite • {files.length} Files</span>
        </div>

        {/* Viewport Width Controls & Theme Indicator */}
        <div className="flex items-center space-x-2">
          <div className="bg-[#121214] p-0.5 rounded-lg border border-[#2B2B2F] flex items-center space-x-0.5">
            <button
              onClick={() => setViewport('desktop')}
              className={`p-1.5 rounded-md text-xs cursor-pointer ${
                viewport === 'desktop' ? 'bg-zinc-700 text-white' : 'text-zinc-400 hover:text-white'
              }`}
              title="Desktop View (100%)"
            >
              <Laptop className="w-3.5 h-3.5" />
            </button>
            <button
              onClick={() => setViewport('tablet')}
              className={`p-1.5 rounded-md text-xs cursor-pointer ${
                viewport === 'tablet' ? 'bg-zinc-700 text-white' : 'text-zinc-400 hover:text-white'
              }`}
              title="Tablet View (768px)"
            >
              <Tablet className="w-3.5 h-3.5" />
            </button>
            <button
              onClick={() => setViewport('mobile')}
              className={`p-1.5 rounded-md text-xs cursor-pointer ${
                viewport === 'mobile' ? 'bg-zinc-700 text-white' : 'text-zinc-400 hover:text-white'
              }`}
              title="Mobile View (390px)"
            >
              <Smartphone className="w-3.5 h-3.5" />
            </button>
          </div>

          <div
            className="hidden md:inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-mono font-bold border"
            style={{
              backgroundColor: palette.badgeBg,
              color: palette.badgeText,
              borderColor: palette.badgeBorder || palette.border,
            }}
          >
            <span className="w-2 h-2 rounded-full" style={{ backgroundColor: palette.primary }} />
            <span>Theme: {theme.name}</span>
          </div>
        </div>
      </div>

      {/* Main Sandbox Frame Container */}
      <div className="flex-1 overflow-y-auto bg-[#121214] p-4 flex justify-center items-start min-h-[580px]">
        <div
          key={key}
          className={`${viewportWidthClass} rounded-2xl overflow-hidden shadow-2xl transition-all duration-300 border`}
          style={{
            backgroundColor: palette.background,
            borderColor: palette.border,
            color: palette.text,
            fontFamily: isMono ? '"JetBrains Mono", monospace' : 'inherit',
          }}
        >
          {/* Top Banner inside Preview App */}
          <div className="p-6 sm:p-8 space-y-6">
            {/* Header */}
            <header
              className="rounded-2xl p-6 shadow-md flex flex-col md:flex-row md:items-center justify-between gap-4 transition-all"
              style={{
                backgroundColor: palette.surface,
                borderColor: palette.border,
                borderWidth: '1px',
                borderStyle: 'solid',
                color: palette.text,
              }}
            >
              <div className="space-y-2">
                <div className="flex flex-wrap items-center gap-2">
                  <span
                    className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-mono font-semibold uppercase tracking-wider border"
                    style={{
                      backgroundColor: palette.badgeBg,
                      color: palette.badgeText,
                      borderColor: palette.badgeBorder || palette.border,
                    }}
                  >
                    <Sparkles className="w-3 h-3" />
                    {project.preferred_tech_stack.split('+')[0].trim()} Application
                  </span>

                  <span
                    className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-mono font-medium border"
                    style={{
                      backgroundColor: palette.badgeBg,
                      color: palette.badgeText,
                      borderColor: palette.badgeBorder || palette.border,
                    }}
                  >
                    <span className="w-2 h-2 rounded-full" style={{ backgroundColor: palette.primary }} />
                    Theme: {theme.name}
                  </span>
                </div>

                <h1 className="text-2xl sm:text-3xl font-bold tracking-tight" style={{ color: palette.text }}>
                  {project.name}
                </h1>
                <p className="text-xs sm:text-sm max-w-2xl leading-relaxed" style={{ color: palette.textMuted }}>
                  {project.business_idea}
                </p>
              </div>

              {/* Action Buttons */}
              <div className="flex items-center gap-2 shrink-0">
                <button
                  type="button"
                  onClick={() => setIsAddModalOpen(true)}
                  className="px-4 py-2 rounded-xl text-xs font-semibold flex items-center gap-2 shadow-sm transition-all cursor-pointer hover:opacity-90"
                  style={{
                    backgroundColor: palette.buttonBg,
                    color: palette.buttonText,
                  }}
                >
                  <Plus className="w-3.5 h-3.5" />
                  <span>Create Record</span>
                </button>
              </div>
            </header>

            {/* Metrics Dashboard Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
              <div
                className="p-5 rounded-2xl border shadow-sm transition-all"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>Active Records</span>
                  <Layers className="w-4 h-4" style={{ color: palette.primary }} />
                </div>
                <div className="text-2xl font-bold mt-2" style={{ color: palette.text }}>
                  {items.length}
                </div>
                <div className="text-[11px] font-mono mt-1" style={{ color: palette.accent || palette.primary }}>
                  +12.4% this week
                </div>
              </div>

              <div
                className="p-5 rounded-2xl border shadow-sm transition-all"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>System Health</span>
                  <Zap className="w-4 h-4" style={{ color: palette.secondary }} />
                </div>
                <div className="text-2xl font-bold mt-2" style={{ color: palette.text }}>
                  99.98%
                </div>
                <div className="text-[11px] font-mono mt-1 text-emerald-500">
                  Healthy & Online
                </div>
              </div>

              <div
                className="p-5 rounded-2xl border shadow-sm transition-all"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>Theme Styling</span>
                  <Sparkles className="w-4 h-4" style={{ color: palette.primary }} />
                </div>
                <div className="text-2xl font-bold mt-2 capitalize" style={{ color: palette.text }}>
                  {isDark ? 'Dark Mode' : 'Light Mode'}
                </div>
                <div className="text-[11px] font-mono mt-1" style={{ color: palette.textMuted }}>
                  {theme.palette.primary} primary
                </div>
              </div>
            </div>

            {/* Content Control Bar */}
            <div
              className="p-3 rounded-2xl border flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-3 shadow-xs"
              style={{
                backgroundColor: palette.surface,
                borderColor: palette.border,
              }}
            >
              {/* Search */}
              <div className="relative flex-1">
                <Search className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2" style={{ color: palette.textMuted }} />
                <input
                  type="text"
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                  placeholder="Search live records..."
                  className="w-full pl-9 pr-3 py-1.5 rounded-xl text-xs border outline-none font-sans"
                  style={{
                    backgroundColor: palette.background,
                    borderColor: palette.border,
                    color: palette.text,
                  }}
                />
              </div>

              {/* Status Filter */}
              <div className="flex items-center space-x-1.5 overflow-x-auto text-xs">
                {(['all', 'Completed', 'In Progress', 'Pending'] as const).map((st) => (
                  <button
                    key={st}
                    onClick={() => setFilter(st)}
                    className="px-3 py-1 rounded-xl text-xs font-medium cursor-pointer transition-colors"
                    style={
                      filter === st
                        ? {
                            backgroundColor: palette.primary,
                            color: palette.buttonText,
                          }
                        : {
                            backgroundColor: 'transparent',
                            color: palette.textMuted,
                          }
                    }
                  >
                    {st === 'all' ? 'All' : st}
                  </button>
                ))}
              </div>
            </div>

            {/* Items Table / Card List */}
            <div
              className="rounded-2xl border overflow-hidden shadow-sm"
              style={{
                backgroundColor: palette.cardBg,
                borderColor: palette.border,
              }}
            >
              <div
                className="px-5 py-3 border-b flex items-center justify-between text-xs font-mono font-bold tracking-wider uppercase"
                style={{
                  backgroundColor: palette.surface,
                  borderColor: palette.border,
                  color: palette.textMuted,
                }}
              >
                <span>Entity / Pipeline</span>
                <span>Status & Metric</span>
              </div>

              <div className="divide-y" style={{ borderColor: palette.border }}>
                {filteredItems.map((item) => (
                  <div
                    key={item.id}
                    className="p-4 sm:p-5 flex items-center justify-between gap-4 transition-colors hover:opacity-95"
                    style={{
                      borderBottom: `1px solid ${palette.border}`,
                    }}
                  >
                    <div className="space-y-1 min-w-0">
                      <div className="flex items-center space-x-2">
                        <span
                          className="px-2 py-0.5 rounded-md text-[10px] font-mono font-bold border"
                          style={{
                            backgroundColor: palette.badgeBg,
                            color: palette.badgeText,
                            borderColor: palette.badgeBorder || palette.border,
                          }}
                        >
                          {item.id}
                        </span>
                        <h4 className="text-sm font-semibold truncate" style={{ color: palette.text }}>
                          {item.title}
                        </h4>
                      </div>
                      <div className="flex items-center space-x-3 text-xs" style={{ color: palette.textMuted }}>
                        <span>{item.category}</span>
                        <span>•</span>
                        <span>{item.date}</span>
                      </div>
                    </div>

                    <div className="flex items-center space-x-3 shrink-0">
                      <button
                        onClick={() => handleToggleStatus(item.id)}
                        className="px-2.5 py-1 rounded-full text-xs font-mono font-medium border cursor-pointer transition-transform hover:scale-105"
                        style={
                          item.status === 'Completed'
                            ? { backgroundColor: 'rgba(34, 197, 94, 0.15)', color: '#22C55E', borderColor: 'rgba(34, 197, 94, 0.3)' }
                            : item.status === 'In Progress'
                            ? { backgroundColor: palette.badgeBg, color: palette.primary, borderColor: palette.badgeBorder || palette.border }
                            : { backgroundColor: 'rgba(234, 179, 8, 0.15)', color: '#EAB308', borderColor: 'rgba(234, 179, 8, 0.3)' }
                        }
                      >
                        {item.status}
                      </button>

                      <button
                        onClick={() => handleDeleteItem(item.id)}
                        title="Delete record"
                        className="p-1 rounded-md text-red-400 hover:text-red-500 hover:bg-red-500/10 transition-colors cursor-pointer"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>
                ))}

                {filteredItems.length === 0 && (
                  <div className="py-12 text-center text-xs" style={{ color: palette.textMuted }}>
                    No matching records found. Click &quot;Create Record&quot; to add one.
                  </div>
                )}
              </div>
            </div>

            {/* Design Tokens Palette Bar */}
            <div
              className="p-4 rounded-2xl border text-xs space-y-2"
              style={{
                backgroundColor: palette.surface,
                borderColor: palette.border,
              }}
            >
              <div className="flex items-center justify-between text-[11px] font-mono font-bold uppercase tracking-wider" style={{ color: palette.textMuted }}>
                <span>Selected Theme Color Swatches</span>
                <span>Palette: {theme.name}</span>
              </div>
              <div className="flex flex-wrap items-center gap-2 pt-1">
                {[
                  { label: 'Primary', color: palette.primary },
                  { label: 'Secondary', color: palette.secondary },
                  { label: 'Accent', color: palette.accent },
                  { label: 'Background', color: palette.background },
                  { label: 'Surface', color: palette.surface },
                  { label: 'Border', color: palette.border },
                ].map((token) => (
                  <div
                    key={token.label}
                    className="flex items-center space-x-1.5 px-2.5 py-1 rounded-lg border text-[11px] font-mono"
                    style={{
                      backgroundColor: palette.cardBg,
                      borderColor: palette.border,
                      color: palette.text,
                    }}
                  >
                    <span className="w-3 h-3 rounded-full border border-black/10 shrink-0" style={{ backgroundColor: token.color }} />
                    <span style={{ color: palette.textMuted }}>{token.label}:</span>
                    <span className="font-bold">{token.color}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Add Record Modal */}
          {isAddModalOpen && (
            <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-xs">
              <div
                className="w-full max-w-md rounded-2xl p-6 border shadow-2xl space-y-4"
                style={{
                  backgroundColor: palette.surface,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between">
                  <h3 className="text-base font-bold" style={{ color: palette.text }}>
                    Create New Record
                  </h3>
                  <button
                    onClick={() => setIsAddModalOpen(false)}
                    className="text-xs hover:opacity-80 cursor-pointer"
                    style={{ color: palette.textMuted }}
                  >
                    ✕
                  </button>
                </div>

                <form onSubmit={handleAddItem} className="space-y-4">
                  <div>
                    <label className="block text-xs font-medium mb-1" style={{ color: palette.textMuted }}>
                      Record Title *
                    </label>
                    <input
                      type="text"
                      required
                      value={newTitle}
                      onChange={(e) => setNewTitle(e.target.value)}
                      placeholder="e.g. Automated Cashflow Settlement"
                      className="w-full px-3 py-2 rounded-xl text-xs border outline-none font-sans"
                      style={{
                        backgroundColor: palette.background,
                        borderColor: palette.border,
                        color: palette.text,
                      }}
                    />
                  </div>

                  <div>
                    <label className="block text-xs font-medium mb-1" style={{ color: palette.textMuted }}>
                      Category
                    </label>
                    <select
                      value={newCategory}
                      onChange={(e) => setNewCategory(e.target.value)}
                      className="w-full px-3 py-2 rounded-xl text-xs border outline-none font-sans cursor-pointer"
                      style={{
                        backgroundColor: palette.background,
                        borderColor: palette.border,
                        color: palette.text,
                      }}
                    >
                      <option value="Core Feature">Core Feature</option>
                      <option value="Data Model">Data Model</option>
                      <option value="API Router">API Router</option>
                      <option value="Security">Security</option>
                    </select>
                  </div>

                  <div className="flex items-center justify-end space-x-2 pt-2">
                    <button
                      type="button"
                      onClick={() => setIsAddModalOpen(false)}
                      className="px-4 py-2 rounded-xl text-xs font-medium hover:opacity-80 cursor-pointer"
                      style={{ color: palette.textMuted }}
                    >
                      Cancel
                    </button>
                    <button
                      type="submit"
                      className="px-4 py-2 rounded-xl text-xs font-semibold cursor-pointer shadow-sm hover:opacity-90"
                      style={{
                        backgroundColor: palette.buttonBg,
                        color: palette.buttonText,
                      }}
                    >
                      Save Record
                    </button>
                  </div>
                </form>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
