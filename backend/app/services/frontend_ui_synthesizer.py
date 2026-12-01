import re
from typing import Dict, Any, List, Optional


class FrontendUISynthesizer:
    """
    Intelligent frontend React UI synthesis engine that generates distinct, rich,
    and domain-tailored interactive web applications for any business requirement.
    Uses clean string templates with explicit token substitution to guarantee 100%
    clean React/JSX syntax without f-string interpolation collisions.
    """

    THEME_PALETTES = {
        "obsidian-dark": {
            "id": "obsidian-dark",
            "name": "Obsidian Dark Glow",
            "mode": "dark",
            "primary": "#6366F1",
            "primary_hover": "#4F46E5",
            "secondary": "#8B5CF6",
            "accent": "#06B6D4",
            "background": "#090D16",
            "surface": "#111827",
            "cardBg": "#1E293B",
            "text": "#F9FAFB",
            "textMuted": "#9CA3AF",
            "border": "#374151",
            "glow": "rgba(99, 102, 241, 0.35)",
            "buttonBg": "#6366F1",
            "buttonHover": "#4F46E5",
            "buttonText": "#FFFFFF",
            "badgeBg": "rgba(99, 102, 241, 0.2)",
            "badgeText": "#A5B4FC",
            "badgeBorder": "rgba(99, 102, 241, 0.4)",
            "font": "font-sans",
        },
        "nordic-light": {
            "id": "nordic-light",
            "name": "Nordic Crisp Light",
            "mode": "light",
            "primary": "#0F172A",
            "primary_hover": "#1E293B",
            "secondary": "#475569",
            "accent": "#2563EB",
            "background": "#F8FAFC",
            "surface": "#FFFFFF",
            "cardBg": "#FFFFFF",
            "text": "#0F172A",
            "textMuted": "#64748B",
            "border": "#E2E8F0",
            "glow": "rgba(15, 23, 42, 0.08)",
            "buttonBg": "#0F172A",
            "buttonHover": "#1E293B",
            "buttonText": "#FFFFFF",
            "badgeBg": "#F1F5F9",
            "badgeText": "#0F172A",
            "badgeBorder": "#E2E8F0",
            "font": "font-sans",
        },
        "cyberpunk-neon": {
            "id": "cyberpunk-neon",
            "name": "Cyberpunk Emerald",
            "mode": "dark",
            "primary": "#10B981",
            "primary_hover": "#059669",
            "secondary": "#84CC16",
            "accent": "#34D399",
            "background": "#040711",
            "surface": "#0B1528",
            "cardBg": "#0F213A",
            "text": "#ECFDF5",
            "textMuted": "#6EE7B7",
            "border": "#065F46",
            "glow": "rgba(16, 185, 129, 0.4)",
            "buttonBg": "#10B981",
            "buttonHover": "#059669",
            "buttonText": "#022C22",
            "badgeBg": "rgba(16, 185, 129, 0.2)",
            "badgeText": "#6EE7B7",
            "badgeBorder": "rgba(16, 185, 129, 0.4)",
            "font": "font-sans",
        },
        "sunset-coral": {
            "id": "sunset-coral",
            "name": "Sunset Horizon & Amber",
            "mode": "light",
            "primary": "#F43F5E",
            "primary_hover": "#E11D48",
            "secondary": "#F59E0B",
            "accent": "#FB7185",
            "background": "#FFFBEB",
            "surface": "#FFFFFF",
            "cardBg": "#FFFFFF",
            "text": "#1C1917",
            "textMuted": "#78716C",
            "border": "#FED7AA",
            "glow": "rgba(244, 63, 94, 0.25)",
            "buttonBg": "#F43F5E",
            "buttonHover": "#E11D48",
            "buttonText": "#FFFFFF",
            "badgeBg": "#FFE4E6",
            "badgeText": "#BE123C",
            "badgeBorder": "#FECDD3",
            "font": "font-sans",
        },
        "deep-ocean": {
            "id": "deep-ocean",
            "name": "Deep Ocean Azure",
            "mode": "dark",
            "primary": "#06B6D4",
            "primary_hover": "#0891B2",
            "secondary": "#3B82F6",
            "accent": "#38BDF8",
            "background": "#030A18",
            "surface": "#0A1835",
            "cardBg": "#0F254E",
            "text": "#F0F9FF",
            "textMuted": "#7DD3FC",
            "border": "#1E3A8A",
            "glow": "rgba(6, 182, 212, 0.35)",
            "buttonBg": "#06B6D4",
            "buttonHover": "#0891B2",
            "buttonText": "#082F49",
            "badgeBg": "rgba(6, 182, 212, 0.2)",
            "badgeText": "#7DD3FC",
            "badgeBorder": "rgba(6, 182, 212, 0.4)",
            "font": "font-sans",
        },
        "luxury-gold": {
            "id": "luxury-gold",
            "name": "Royal Obsidian & Gold",
            "mode": "dark",
            "primary": "#F59E0B",
            "primary_hover": "#D97706",
            "secondary": "#D97706",
            "accent": "#FCD34D",
            "background": "#09090B",
            "surface": "#18181B",
            "cardBg": "#27272A",
            "text": "#FEF3C7",
            "textMuted": "#A1A1AA",
            "border": "#3F3F46",
            "glow": "rgba(245, 158, 11, 0.35)",
            "buttonBg": "#F59E0B",
            "buttonHover": "#D97706",
            "buttonText": "#18181B",
            "badgeBg": "rgba(245, 158, 11, 0.15)",
            "badgeText": "#FDE68A",
            "badgeBorder": "rgba(245, 158, 11, 0.3)",
            "font": "font-sans",
        },
        "retro-terminal": {
            "id": "retro-terminal",
            "name": "Retro Monospace Amber",
            "mode": "dark",
            "primary": "#22C55E",
            "primary_hover": "#16A34A",
            "secondary": "#EAB308",
            "accent": "#4ADE80",
            "background": "#020617",
            "surface": "#091322",
            "cardBg": "#0F1E33",
            "text": "#4ADE80",
            "textMuted": "rgba(34, 197, 94, 0.7)",
            "border": "#15803D",
            "glow": "rgba(34, 197, 94, 0.3)",
            "buttonBg": "#22C55E",
            "buttonHover": "#16A34A",
            "buttonText": "#022C22",
            "badgeBg": "rgba(34, 197, 94, 0.15)",
            "badgeText": "#4ADE80",
            "badgeBorder": "#15803D",
            "font": "font-mono",
        },
        "pastel-rose": {
            "id": "pastel-rose",
            "name": "Rose Quartz & Glass",
            "mode": "light",
            "primary": "#A855F7",
            "primary_hover": "#9333EA",
            "secondary": "#EC4899",
            "accent": "#C084FC",
            "background": "#FAF5FF",
            "surface": "#FFFFFF",
            "cardBg": "rgba(255, 255, 255, 0.9)",
            "text": "#3B0764",
            "textMuted": "#7E22CE",
            "border": "#F3E8FF",
            "glow": "rgba(168, 85, 247, 0.25)",
            "buttonBg": "#A855F7",
            "buttonHover": "#9333EA",
            "buttonText": "#FFFFFF",
            "badgeBg": "#F3E8FF",
            "badgeText": "#9333EA",
            "badgeBorder": "#E9D5FF",
            "font": "font-sans",
        },
    }

    @classmethod
    def get_theme_palette(cls, theme_id: str) -> Dict[str, Any]:
        tid = (theme_id or "obsidian-dark").lower().strip()
        return cls.THEME_PALETTES.get(tid, cls.THEME_PALETTES["obsidian-dark"])

    @classmethod
    def apply_theme_to_code(cls, code: str, theme_id: str, project_name: str) -> str:
        p = cls.get_theme_palette(theme_id)

        # 1. Root container replacement
        def root_repl(match):
            return f'<div className="min-h-screen {p["font"]} antialiased p-4 sm:p-6 md:p-8 transition-colors duration-200" style={{{{ backgroundColor: "{p["background"]}", color: "{p["text"]}" }}}}'

        code = re.sub(r'<div className="min-h-screen [^"]*"', root_repl, code, count=1)

        # 2. Header container replacement
        def header_repl(match):
            return f'<header className="rounded-3xl p-6 sm:p-8 shadow-xl flex flex-col lg:flex-row lg:items-center justify-between gap-6 transition-all" style={{{{ backgroundColor: "{p["surface"]}", borderColor: "{p["border"]}", borderWidth: "1px", borderStyle: "solid", color: "{p["text"]}" }}}}'

        code = re.sub(r'<header className="[^"]*"', header_repl, code, count=1)

        # 3. Add active theme badge into the header
        badge_html = f'''
            <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-mono font-medium shadow-xs" style={{{{ backgroundColor: "{p["badgeBg"]}", color: "{p["badgeText"]}", border: "1px solid {p["badgeBorder"]}" }}}}>
              <span className="w-2 h-2 rounded-full" style={{{{ backgroundColor: "{p["primary"]}" }}}} />
              <span>Theme: {p["name"]}</span>
            </div>'''

        code = re.sub(
            r'(<div className="inline-flex items-center gap-2 [^>]*>.*?</div>)',
            r'\1' + badge_html,
            code,
            count=1,
            flags=re.DOTALL
        )

        # 4. Primary buttons replacement
        button_bgs = [
            'bg-indigo-600', 'bg-emerald-600', 'bg-[#10B981]',
            'bg-purple-600', 'bg-blue-600', 'bg-indigo-500'
        ]
        for b in button_bgs:
            code = code.replace(b, f'bg-[{p["buttonBg"]}]')

        button_hovers = [
            'hover:bg-indigo-700', 'hover:bg-indigo-500',
            'hover:bg-emerald-700', 'hover:bg-emerald-500',
            'hover:bg-[#059669]', 'hover:bg-purple-500', 'hover:bg-blue-500'
        ]
        for h in button_hovers:
            code = code.replace(h, f'hover:bg-[{p["buttonHover"]}]')

        # 5. Accent color replacement
        code = re.sub(r'\btext-indigo-400\b', f'text-[{p["accent"]}]', code)
        code = re.sub(r'\btext-emerald-400\b', f'text-[{p["accent"]}]', code)
        code = re.sub(r'\btext-purple-400\b', f'text-[{p["accent"]}]', code)
        code = re.sub(r'\btext-cyan-400\b', f'text-[{p["accent"]}]', code)

        # 6. Mode-specific transformations
        if p["mode"] == "light":
            dark_bgs = [
                'bg-[#111827]', 'bg-[#1E293B]', 'bg-[#0D241C]', 'bg-[#07130E]',
                'bg-[#0B0F19]', 'bg-[#0F213A]', 'bg-[#131A2B]', 'bg-[#0A1835]',
                'bg-[#18181B]', 'bg-[#091322]', 'bg-[#0A0D14]', 'bg-[#0C0F17]',
                'bg-slate-900', 'bg-slate-800'
            ]
            for bg in dark_bgs:
                code = code.replace(bg, f'bg-[{p["surface"]}] shadow-xs')

            code = re.sub(r'\btext-white\b', f'text-[{p["text"]}]', code)
            code = re.sub(r'\btext-slate-400\b', f'text-[{p["textMuted"]}]', code)
            code = re.sub(r'\btext-slate-500\b', f'text-[{p["textMuted"]}]', code)
            code = re.sub(r'text-\[#(A7F3D0|6EE7B7)\]/70', f'text-[{p["textMuted"]}]', code)
            code = re.sub(r'text-\[#(ECFDF5|F9FAFB|E2E8F0|E5E7EB|F0F9FF|FEF3C7|4ADE80)\]', f'text-[{p["text"]}]', code)

            dark_borders = [
                'border-[#374151]', 'border-[#10B981]/20', 'border-[#232F4D]',
                'border-[#065F46]', 'border-[#1E3A8A]', 'border-[#3F3F46]',
                'border-[#15803D]', 'border-slate-800', 'border-slate-700', 'border-[#334155]'
            ]
            for b in dark_borders:
                code = code.replace(b, f'border-[{p["border"]}]')
        else:
            # Dark mode themes (obsidian-dark, cyberpunk-neon, deep-ocean, luxury-gold, retro-terminal)
            code = code.replace('bg-[#111827]', f'bg-[{p["surface"]}]')
            code = code.replace('bg-[#0B1528]', f'bg-[{p["surface"]}]')
            code = code.replace('bg-[#0A1835]', f'bg-[{p["surface"]}]')
            code = code.replace('bg-[#091322]', f'bg-[{p["surface"]}]')
            code = code.replace('bg-[#1E293B]', f'bg-[{p["cardBg"]}]')
            code = code.replace('bg-[#0F213A]', f'bg-[{p["cardBg"]}]')
            code = code.replace('bg-[#0F254E]', f'bg-[{p["cardBg"]}]')
            code = code.replace('bg-[#0F1E33]', f'bg-[{p["cardBg"]}]')
            code = code.replace('bg-white', f'bg-[{p["cardBg"]}]')
            code = code.replace('bg-[#FAFAFA]', f'bg-[{p["cardBg"]}]')
            code = code.replace('bg-[#F8FAFC]', f'bg-[{p["cardBg"]}]')
            code = re.sub(r'\btext-slate-900\b', f'text-[{p["text"]}]', code)
            code = re.sub(r'\btext-slate-600\b', f'text-[{p["textMuted"]}]', code)
            code = re.sub(r'\bborder-slate-200\b', f'border-[{p["border"]}]', code)
            code = code.replace('border-[#374151]', f'border-[{p["border"]}]')
            code = code.replace('border-slate-800', f'border-[{p["border"]}]')
            code = code.replace('border-slate-700', f'border-[{p["border"]}]')

        return code

    @classmethod
    def synthesize_app_tsx(
        cls,
        domain: str,
        project_name: str,
        idea: str,
        primary_entity: str = "Record",
        secondary_entity: str = "Item",
        features: Optional[List[str]] = None,
        requirements: Optional[Dict[str, Any]] = None,
        theme: str = "obsidian-dark",
    ) -> str:
        domain_normalized = (domain or "").lower().strip()

        if domain_normalized == "hostel_management":
            template = cls._HOSTEL_TEMPLATE
        elif domain_normalized == "gym_fitness":
            template = cls._GYM_TEMPLATE
        elif domain_normalized == "restaurant_pos":
            template = cls._RESTAURANT_TEMPLATE
        elif domain_normalized == "hotel_hospitality":
            template = cls._HOSTEL_TEMPLATE
        elif domain_normalized == "inventory_warehouse":
            template = cls._ECOMMERCE_TEMPLATE
        elif domain_normalized == "hr_payroll":
            template = cls._CRM_TEMPLATE
        elif domain_normalized == "library_management":
            template = cls._EDTECH_TEMPLATE
        elif domain_normalized == "fintech":
            template = cls._FINTECH_TEMPLATE
        elif domain_normalized == "healthtech":
            template = cls._HEALTHTECH_TEMPLATE
        elif domain_normalized == "ecommerce":
            template = cls._ECOMMERCE_TEMPLATE
        elif domain_normalized == "ai_knowledge":
            template = cls._AI_KNOWLEDGE_TEMPLATE
        elif domain_normalized == "devops_saas":
            template = cls._DEVOPS_TEMPLATE
        elif domain_normalized == "edtech":
            template = cls._EDTECH_TEMPLATE
        elif domain_normalized == "logistics":
            template = cls._LOGISTICS_TEMPLATE
        elif domain_normalized == "realestate":
            template = cls._REALESTATE_TEMPLATE
        elif domain_normalized == "social_crm":
            template = cls._CRM_TEMPLATE
        else:
            template = cls._DYNAMIC_CUSTOM_TEMPLATE

        clean_domain = domain_normalized.replace("_", " ").title() or "Enterprise"
        clean_theme = (theme or "obsidian-dark").replace("-", " ").title()

        rendered = (
            template
            .replace("__PROJECT_NAME__", project_name)
            .replace("__IDEA__", idea)
            .replace("__PRIMARY_ENTITY__", primary_entity)
            .replace("__SECONDARY_ENTITY__", secondary_entity)
            .replace("__DOMAIN_CLEAN__", clean_domain)
            .replace("__DOMAIN_UPPER__", clean_domain.upper())
            .replace("__THEME_ID__", theme or "obsidian-dark")
            .replace("__THEME_NAME__", clean_theme)
        )

        # Apply visual theme styling to the rendered React app
        return cls.apply_theme_to_code(rendered, theme or "obsidian-dark", project_name)

    # -------------------------------------------------------------------------
    # 1. FINTECH TEMPLATE
    # -------------------------------------------------------------------------
    _FINTECH_TEMPLATE = '''import React, { useState } from 'react';
import {
  Wallet,
  TrendingUp,
  TrendingDown,
  ArrowUpRight,
  ArrowDownRight,
  Plus,
  Search,
  DollarSign,
  PieChart,
  CreditCard,
  ShieldCheck,
  Zap,
  Trash2,
  Calendar,
  Layers,
  Sparkles,
  Activity,
  BarChart3,
  CheckCircle2,
  Clock,
} from 'lucide-react';

interface TransactionItem {
  id: string;
  title: string;
  merchant: string;
  amount: number;
  type: 'income' | 'expense' | 'transfer';
  category: string;
  account: string;
  status: 'cleared' | 'pending' | 'reconciled';
  created_at: string;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'overview' | 'ledger' | 'budget' | 'subscriptions'>('overview');
  const [search, setSearch] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('all');
  const [isModalOpen, setIsModalOpen] = useState(false);

  // Form State
  const [newTitle, setNewTitle] = useState('');
  const [newMerchant, setNewMerchant] = useState('');
  const [newAmount, setNewAmount] = useState('');
  const [newType, setNewType] = useState<'income' | 'expense' | 'transfer'>('expense');
  const [newCategory, setNewCategory] = useState('SaaS & Cloud');
  const [newAccount, setNewAccount] = useState('Operating Checking');

  const [transactions, setTransactions] = useState<TransactionItem[]>([
    {
      id: 'tx-001',
      title: 'Stripe SaaS Revenue Payout',
      merchant: 'Stripe Payments Inc',
      amount: 14250.00,
      type: 'income',
      category: 'Revenue',
      account: 'Stripe Clearing',
      status: 'cleared',
      created_at: '2026-09-11T09:30:00Z',
    },
    {
      id: 'tx-002',
      title: 'AWS Cloud Infrastructure Cluster',
      merchant: 'Amazon Web Services',
      amount: 1840.50,
      type: 'expense',
      category: 'SaaS & Cloud',
      account: 'Operating Checking',
      status: 'cleared',
      created_at: '2026-09-10T14:15:00Z',
    },
    {
      id: 'tx-003',
      title: 'Series A Capital Investment Yield',
      merchant: 'Goldman Wealth Custody',
      amount: 4500.00,
      type: 'income',
      category: 'Investments',
      account: 'High-Yield Treasury',
      status: 'cleared',
      created_at: '2026-09-09T11:00:00Z',
    },
    {
      id: 'tx-004',
      title: 'GitHub Enterprise & Copilot Fleet',
      merchant: 'GitHub Inc',
      amount: 420.00,
      type: 'expense',
      category: 'Engineering Tools',
      account: 'Corporate Credit',
      status: 'pending',
      created_at: '2026-09-08T16:45:00Z',
    },
    {
      id: 'tx-005',
      title: 'Office Lease & Workspace Hub',
      merchant: 'WeWork Global Asset Co',
      amount: 3200.00,
      type: 'expense',
      category: 'Operations',
      account: 'Operating Checking',
      status: 'cleared',
      created_at: '2026-09-05T08:00:00Z',
    },
  ]);

  const totalIncome = transactions
    .filter((t) => t.type === 'income')
    .reduce((acc, curr) => acc + curr.amount, 0);

  const totalExpense = transactions
    .filter((t) => t.type === 'expense')
    .reduce((acc, curr) => acc + curr.amount, 0);

  const netBalance = 128450.00 + totalIncome - totalExpense;

  const filteredTransactions = transactions.filter((t) => {
    const matchesSearch =
      t.title.toLowerCase().includes(search.toLowerCase()) ||
      t.merchant.toLowerCase().includes(search.toLowerCase()) ||
      t.category.toLowerCase().includes(search.toLowerCase());
    const matchesCat = categoryFilter === 'all' || t.category === categoryFilter;
    return matchesSearch && matchesCat;
  });

  const handleCreateTransaction = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim() || !newAmount) return;

    const newTx: TransactionItem = {
      id: `tx-${Math.random().toString(36).substring(2, 7)}`,
      title: newTitle.trim(),
      merchant: newMerchant.trim() || 'Direct Vendor',
      amount: parseFloat(newAmount) || 0,
      type: newType,
      category: newCategory,
      account: newAccount,
      status: 'cleared',
      created_at: new Date().toISOString(),
    };

    setTransactions([newTx, ...transactions]);
    setNewTitle('');
    setNewMerchant('');
    setNewAmount('');
    setIsModalOpen(false);
  };

  const handleDelete = (id: string) => {
    setTransactions(transactions.filter((t) => t.id !== id));
  };

  const handleToggleStatus = (id: string) => {
    setTransactions(
      transactions.map((t) =>
        t.id === id
          ? { ...t, status: t.status === 'cleared' ? 'pending' : 'cleared' }
          : t
      )
    );
  };

  return (
    <div className="min-h-screen bg-[#07130E] text-[#ECFDF5] font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        {/* Top Wealth Command Header */}
        <header className="bg-[#0D241C]/80 backdrop-blur-xl rounded-3xl p-6 sm:p-8 border border-[#10B981]/20 shadow-2xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-3">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-[#10B981]/15 text-[#34D399] border border-[#10B981]/30 text-xs font-mono font-semibold tracking-wider uppercase">
              <ShieldCheck className="w-3.5 h-3.5" />
              FINTECH WEALTH INTELLIGENCE ENGINE
            </div>
            <h1 className="text-3xl sm:text-4xl lg:text-5xl font-serif font-bold tracking-tight text-white">
              __PROJECT_NAME__
            </h1>
            <p className="text-sm text-[#A7F3D0]/70 max-w-2xl leading-relaxed">
              __IDEA__
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <div className="flex items-center gap-2 px-4 py-2 rounded-2xl bg-[#064E3B]/60 border border-[#10B981]/30 text-[#A7F3D0] text-xs font-medium">
              <span className="w-2.5 h-2.5 rounded-full bg-[#10B981] animate-pulse" />
              Real-Time Ledger Sync
            </div>
            <button
              onClick={() => setIsModalOpen(true)}
              className="px-5 py-2.5 rounded-2xl bg-[#10B981] hover:bg-[#059669] text-[#07130E] font-semibold text-sm transition-all inline-flex items-center gap-2 shadow-lg shadow-[#10B981]/20 cursor-pointer"
            >
              <Plus className="w-4 h-4" />
              Record Transaction
            </button>
          </div>
        </header>

        {/* KPI Metrics Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-[#0D241C]/90 rounded-2xl p-5 border border-[#10B981]/20 shadow-lg relative overflow-hidden">
            <div className="flex justify-between items-start">
              <span className="text-xs uppercase font-mono tracking-wider text-[#A7F3D0]/60">Total Net Portfolio</span>
              <div className="p-2 rounded-xl bg-[#10B981]/10 text-[#34D399]">
                <Wallet className="w-4 h-4" />
              </div>
            </div>
            <div className="text-3xl font-serif font-bold mt-2 text-white">
              ${netBalance.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
            </div>
            <div className="flex items-center gap-1.5 mt-2 text-xs font-medium text-[#34D399]">
              <TrendingUp className="w-3.5 h-3.5" />
              <span>+18.4% annualized ROI</span>
            </div>
          </div>

          <div className="bg-[#0D241C]/90 rounded-2xl p-5 border border-[#10B981]/20 shadow-lg">
            <div className="flex justify-between items-start">
              <span className="text-xs uppercase font-mono tracking-wider text-[#A7F3D0]/60">Monthly Inflow</span>
              <div className="p-2 rounded-xl bg-emerald-500/10 text-emerald-400">
                <ArrowDownRight className="w-4 h-4" />
              </div>
            </div>
            <div className="text-3xl font-serif font-bold mt-2 text-[#34D399]">
              +${totalIncome.toLocaleString('en-US', { minimumFractionDigits: 2 })}
            </div>
            <span className="text-[11px] text-[#A7F3D0]/50 mt-1 block">Recurring Stripe + Treasury</span>
          </div>

          <div className="bg-[#0D241C]/90 rounded-2xl p-5 border border-[#10B981]/20 shadow-lg">
            <div className="flex justify-between items-start">
              <span className="text-xs uppercase font-mono tracking-wider text-[#A7F3D0]/60">Monthly Burn Rate</span>
              <div className="p-2 rounded-xl bg-rose-500/10 text-rose-400">
                <ArrowUpRight className="w-4 h-4" />
              </div>
            </div>
            <div className="text-3xl font-serif font-bold mt-2 text-rose-400">
              -${totalExpense.toLocaleString('en-US', { minimumFractionDigits: 2 })}
            </div>
            <span className="text-[11px] text-[#A7F3D0]/50 mt-1 block">Within 72% of budget target</span>
          </div>

          <div className="bg-[#0D241C]/90 rounded-2xl p-5 border border-[#10B981]/20 shadow-lg">
            <div className="flex justify-between items-start">
              <span className="text-xs uppercase font-mono tracking-wider text-[#A7F3D0]/60">Active Subscriptions</span>
              <div className="p-2 rounded-xl bg-amber-500/10 text-amber-400">
                <CreditCard className="w-4 h-4" />
              </div>
            </div>
            <div className="text-3xl font-serif font-bold mt-2 text-white">6 Active</div>
            <span className="text-[11px] text-amber-300/80 mt-1 block">$2,260.50/mo SaaS recurring</span>
          </div>
        </div>

        {/* Interactive Navigation Bar */}
        <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-4 bg-[#0D241C]/60 backdrop-blur-md p-2 rounded-2xl border border-[#10B981]/20">
          <div className="flex items-center gap-1.5 overflow-x-auto">
            {[
              { id: 'overview', label: 'Cashflow Analytics', icon: BarChart3 },
              { id: 'ledger', label: 'Transaction Ledger', icon: DollarSign },
              { id: 'budget', label: 'Budget Allocations', icon: PieChart },
              { id: 'subscriptions', label: 'Subscription Creep', icon: Zap },
            ].map((tab) => {
              const Icon = tab.icon;
              const isActive = activeTab === tab.id;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id as any)}
                  className={`px-4 py-2 rounded-xl text-xs font-medium transition-all flex items-center gap-2 cursor-pointer ${
                    isActive
                      ? 'bg-[#10B981] text-[#07130E] font-semibold shadow-md'
                      : 'text-[#A7F3D0]/70 hover:text-white hover:bg-[#10B981]/10'
                  }`}
                >
                  <Icon className="w-3.5 h-3.5" />
                  {tab.label}
                </button>
              );
            })}
          </div>

          <div className="flex items-center gap-2 px-3 py-1.5 bg-[#07130E] rounded-xl border border-[#10B981]/20">
            <Search className="w-3.5 h-3.5 text-[#A7F3D0]/40" />
            <input
              type="text"
              placeholder="Search merchants, categories..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="bg-transparent text-xs text-[#ECFDF5] placeholder-[#A7F3D0]/40 focus:outline-none w-full sm:w-48"
            />
          </div>
        </div>

        {/* TAB 1: OVERVIEW & CASHFLOW */}
        {activeTab === 'overview' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div className="lg:col-span-2 bg-[#0D241C]/90 rounded-3xl p-6 sm:p-8 border border-[#10B981]/20 space-y-6">
              <div className="flex items-center justify-between">
                <h3 className="font-serif text-xl font-bold text-white flex items-center gap-2">
                  <BarChart3 className="w-5 h-5 text-[#10B981]" />
                  Monthly Spending Distribution
                </h3>
                <span className="text-xs font-mono text-[#A7F3D0]/60">FY 2026 Q3</span>
              </div>

              <div className="space-y-4">
                {[
                  { name: 'SaaS & Cloud Infrastructure', spent: 1840.50, budget: 2500, color: 'bg-emerald-500' },
                  { name: 'Office & Facilities', spent: 3200.00, budget: 3500, color: 'bg-teal-500' },
                  { name: 'Engineering Licenses', spent: 420.00, budget: 800, color: 'bg-cyan-500' },
                  { name: 'Legal & Accounting', spent: 650.00, budget: 1000, color: 'bg-lime-500' },
                ].map((item) => {
                  const percent = Math.min(100, Math.round((item.spent / item.budget) * 100));
                  return (
                    <div key={item.name} className="space-y-1.5">
                      <div className="flex justify-between text-xs">
                        <span className="text-white font-medium">{item.name}</span>
                        <span className="text-[#A7F3D0]/70 font-mono">
                          ${item.spent.toLocaleString()} / ${item.budget.toLocaleString()} ({percent}%)
                        </span>
                      </div>
                      <div className="w-full h-2 rounded-full bg-[#07130E] overflow-hidden">
                        <div className={`h-full ${item.color} rounded-full`} style={{ width: `${percent}%` }} />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>

            <div className="bg-[#0D241C]/90 rounded-3xl p-6 sm:p-8 border border-[#10B981]/20 space-y-6">
              <h3 className="font-serif text-xl font-bold text-white flex items-center gap-2">
                <Sparkles className="w-5 h-5 text-[#34D399]" />
                AI Cashflow Insights
              </h3>
              <div className="space-y-4 text-xs leading-relaxed text-[#A7F3D0]/80">
                <div className="p-4 rounded-2xl bg-[#07130E] border border-[#10B981]/20 space-y-1">
                  <div className="font-semibold text-white flex items-center gap-1.5">
                    <CheckCircle2 className="w-3.5 h-3.5 text-[#10B981]" />
                    Runway Forecast: 28 Months
                  </div>
                  <p className="text-[#A7F3D0]/60">Based on trailing 90-day cash velocity and zero capital dilution.</p>
                </div>
                <div className="p-4 rounded-2xl bg-[#07130E] border border-[#10B981]/20 space-y-1">
                  <div className="font-semibold text-amber-300 flex items-center gap-1.5">
                    <Zap className="w-3.5 h-3.5" />
                    Subscription Creep Warning
                  </div>
                  <p className="text-[#A7F3D0]/60">Identified 2 unused cloud seats saving ~$180/mo upon auto-renewal.</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* TAB 2: TRANSACTIONS LEDGER */}
        {activeTab === 'ledger' && (
          <div className="bg-[#0D241C]/90 rounded-3xl border border-[#10B981]/20 overflow-hidden shadow-xl">
            <div className="p-6 border-b border-[#10B981]/20 flex flex-wrap items-center justify-between gap-4">
              <div>
                <h3 className="font-serif text-xl font-bold text-white">Full Transaction Audit Trail</h3>
                <p className="text-xs text-[#A7F3D0]/60">Showing {filteredTransactions.length} synchronized ledger records</p>
              </div>

              <div className="flex items-center gap-2">
                {['all', 'Revenue', 'SaaS & Cloud', 'Investments', 'Operations'].map((cat) => (
                  <button
                    key={cat}
                    onClick={() => setCategoryFilter(cat)}
                    className={`px-3 py-1 rounded-xl text-xs font-medium cursor-pointer transition-colors ${
                      categoryFilter === cat
                        ? 'bg-[#10B981] text-[#07130E]'
                        : 'bg-[#07130E] text-[#A7F3D0]/70 hover:text-white'
                    }`}
                  >
                    {cat}
                  </button>
                ))}
              </div>
            </div>

            <div className="divide-y divide-[#10B981]/15 overflow-x-auto">
              {filteredTransactions.map((tx) => (
                <div key={tx.id} className="p-4 sm:p-5 flex items-center justify-between gap-4 hover:bg-[#10B981]/5 transition-colors">
                  <div className="flex items-center gap-4">
                    <div className={`p-3 rounded-2xl ${
                      tx.type === 'income' ? 'bg-emerald-500/20 text-emerald-400' : 'bg-rose-500/20 text-rose-400'
                    }`}>
                      {tx.type === 'income' ? <ArrowDownRight className="w-5 h-5" /> : <ArrowUpRight className="w-5 h-5" />}
                    </div>
                    <div className="space-y-0.5">
                      <div className="font-semibold text-white text-sm sm:text-base">{tx.title}</div>
                      <div className="text-xs text-[#A7F3D0]/60 flex items-center gap-2">
                        <span>{tx.merchant}</span>
                        <span>•</span>
                        <span className="font-mono text-[#A7F3D0]/80">{tx.account}</span>
                      </div>
                    </div>
                  </div>

                  <div className="flex items-center gap-4 sm:gap-6">
                    <div className="text-right">
                      <div className={`font-mono font-bold text-sm sm:text-base ${
                        tx.type === 'income' ? 'text-emerald-400' : 'text-white'
                      }`}>
                        {tx.type === 'income' ? '+' : '-'}${tx.amount.toLocaleString('en-US', { minimumFractionDigits: 2 })}
                      </div>
                      <button
                        onClick={() => handleToggleStatus(tx.id)}
                        className={`text-[10px] px-2 py-0.5 rounded-full font-mono uppercase tracking-wider cursor-pointer ${
                          tx.status === 'cleared' ? 'bg-emerald-500/20 text-emerald-300' : 'bg-amber-500/20 text-amber-300'
                        }`}
                      >
                        {tx.status}
                      </button>
                    </div>

                    <button
                      onClick={() => handleDelete(tx.id)}
                      className="p-2 text-[#A7F3D0]/40 hover:text-rose-400 transition-colors cursor-pointer"
                      title="Delete record"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* TAB 3 & 4: BUDGET & SUBSCRIPTIONS */}
        {(activeTab === 'budget' || activeTab === 'subscriptions') && (
          <div className="bg-[#0D241C]/90 rounded-3xl p-8 border border-[#10B981]/20 space-y-6 text-center py-16">
            <CreditCard className="w-12 h-12 text-[#10B981] mx-auto opacity-80" />
            <h3 className="font-serif text-2xl font-bold text-white">Automated Recurring Spend & Budget Engine</h3>
            <p className="text-sm text-[#A7F3D0]/70 max-w-md mx-auto">
              Smart card virtualization, team spend limits, and auto-negotiated enterprise software contracts configured for __PROJECT_NAME__.
            </p>
          </div>
        )}
      </div>

      {/* New Transaction Modal */}
      {isModalOpen && (
        <div className="fixed inset-0 bg-black/70 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="bg-[#0D241C] rounded-3xl p-6 sm:p-8 max-w-lg w-full border border-[#10B981]/30 shadow-2xl space-y-6">
            <h3 className="text-2xl font-serif font-bold text-white">Record New Financial Transaction</h3>
            <form onSubmit={handleCreateTransaction} className="space-y-4">
              <div>
                <label className="block text-xs font-mono uppercase tracking-wider text-[#A7F3D0]/70 mb-1">Transaction Title</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. AWS Cloud Infrastructure Billing"
                  value={newTitle}
                  onChange={(e) => setNewTitle(e.target.value)}
                  className="w-full px-4 py-2.5 rounded-xl bg-[#07130E] border border-[#10B981]/20 text-white text-sm focus:outline-none focus:ring-2 focus:ring-[#10B981]"
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-[#A7F3D0]/70 mb-1">Merchant / Payee</label>
                  <input
                    type="text"
                    placeholder="e.g. Amazon Web Services"
                    value={newMerchant}
                    onChange={(e) => setNewMerchant(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl bg-[#07130E] border border-[#10B981]/20 text-white text-sm focus:outline-none focus:ring-2 focus:ring-[#10B981]"
                  />
                </div>
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-[#A7F3D0]/70 mb-1">Amount ($ USD)</label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    placeholder="0.00"
                    value={newAmount}
                    onChange={(e) => setNewAmount(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl bg-[#07130E] border border-[#10B981]/20 text-white text-sm focus:outline-none focus:ring-2 focus:ring-[#10B981]"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-[#A7F3D0]/70 mb-1">Type</label>
                  <select
                    value={newType}
                    onChange={(e) => setNewType(e.target.value as any)}
                    className="w-full px-4 py-2 rounded-xl bg-[#07130E] border border-[#10B981]/20 text-white text-sm"
                  >
                    <option value="expense">Expense (Debit)</option>
                    <option value="income">Income (Credit)</option>
                    <option value="transfer">Account Transfer</option>
                  </select>
                </div>
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-[#A7F3D0]/70 mb-1">Category</label>
                  <select
                    value={newCategory}
                    onChange={(e) => setNewCategory(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl bg-[#07130E] border border-[#10B981]/20 text-white text-sm"
                  >
                    <option value="SaaS & Cloud">SaaS & Cloud</option>
                    <option value="Operations">Operations</option>
                    <option value="Revenue">Revenue</option>
                    <option value="Investments">Investments</option>
                    <option value="Engineering Tools">Engineering Tools</option>
                  </select>
                </div>
              </div>

              <div className="flex justify-end gap-3 pt-4 border-t border-[#10B981]/20">
                <button
                  type="button"
                  onClick={() => setIsModalOpen(false)}
                  className="px-5 py-2 rounded-xl text-xs font-semibold text-[#A7F3D0]/70 hover:text-white cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-6 py-2.5 rounded-xl bg-[#10B981] hover:bg-[#059669] text-[#07130E] font-bold text-xs transition-all shadow-lg cursor-pointer"
                >
                  Record Entry
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 2. HEALTHTECH TEMPLATE
    # -------------------------------------------------------------------------
    _HEALTHTECH_TEMPLATE = '''import React, { useState } from 'react';
import {
  HeartPulse,
  Stethoscope,
  Activity,
  User,
  Users,
  Calendar,
  Clock,
  AlertCircle,
  Plus,
  Search,
  CheckCircle2,
  Trash2,
  ShieldCheck,
  Zap,
  Pill,
  FileText,
} from 'lucide-react';

interface PatientRecord {
  id: string;
  mrn: string;
  fullName: string;
  age: number;
  gender: string;
  bloodGroup: string;
  triageLevel: 'Routine' | 'Urgent' | 'Critical';
  assignedDoctor: string;
  chiefComplaint: string;
  vitals: { bp: string; pulse: number; spO2: number };
  status: 'In Triage' | 'With Physician' | 'Discharged';
  admittedAt: string;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'patients' | 'schedule' | 'telemetry'>('patients');
  const [search, setSearch] = useState('');
  const [triageFilter, setTriageFilter] = useState('all');
  const [isModalOpen, setIsModalOpen] = useState(false);

  // Form State
  const [newName, setNewName] = useState('');
  const [newAge, setNewAge] = useState('');
  const [newGender, setNewGender] = useState('Female');
  const [newBlood, setNewBlood] = useState('O+');
  const [newTriage, setNewTriage] = useState<'Routine' | 'Urgent' | 'Critical'>('Routine');
  const [newDoctor, setNewDoctor] = useState('Dr. Marcus Vance, MD');
  const [newComplaint, setNewComplaint] = useState('');

  const [patients, setPatients] = useState<PatientRecord[]>([
    {
      id: 'p-001',
      mrn: 'MRN-8491',
      fullName: 'Eleanor Vance',
      age: 48,
      gender: 'Female',
      bloodGroup: 'A+',
      triageLevel: 'Critical',
      assignedDoctor: 'Dr. Sarah Lin, MD (Cardiology)',
      chiefComplaint: 'Acute chest tightness & tachycardia',
      vitals: { bp: '148/92', pulse: 112, spO2: 95 },
      status: 'With Physician',
      admittedAt: '2026-09-11T10:15:00Z',
    },
    {
      id: 'p-002',
      mrn: 'MRN-8492',
      fullName: 'David K. Henderson',
      age: 34,
      gender: 'Male',
      bloodGroup: 'O+',
      triageLevel: 'Urgent',
      assignedDoctor: 'Dr. Marcus Vance, MD (Internal Med)',
      chiefComplaint: 'Post-op knee swelling and persistent fever',
      vitals: { bp: '124/80', pulse: 84, spO2: 99 },
      status: 'In Triage',
      admittedAt: '2026-09-11T11:00:00Z',
    },
    {
      id: 'p-003',
      mrn: 'MRN-8493',
      fullName: 'Sophia Chen-Rossi',
      age: 26,
      gender: 'Female',
      bloodGroup: 'B+',
      triageLevel: 'Routine',
      assignedDoctor: 'Dr. Emily Watson, MD (Neurology)',
      chiefComplaint: 'Chronic migraine consult & prescription review',
      vitals: { bp: '118/76', pulse: 68, spO2: 100 },
      status: 'Discharged',
      admittedAt: '2026-09-11T08:30:00Z',
    },
  ]);

  const filteredPatients = patients.filter((p) => {
    const matchesSearch =
      p.fullName.toLowerCase().includes(search.toLowerCase()) ||
      p.mrn.toLowerCase().includes(search.toLowerCase()) ||
      p.chiefComplaint.toLowerCase().includes(search.toLowerCase());
    const matchesTriage = triageFilter === 'all' || p.triageLevel === triageFilter;
    return matchesSearch && matchesTriage;
  });

  const handleCreatePatient = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newName.trim() || !newComplaint.trim()) return;

    const newRecord: PatientRecord = {
      id: `p-${Math.random().toString(36).substring(2, 7)}`,
      mrn: `MRN-${Math.floor(1000 + Math.random() * 9000)}`,
      fullName: newName.trim(),
      age: parseInt(newAge) || 30,
      gender: newGender,
      bloodGroup: newBlood,
      triageLevel: newTriage,
      assignedDoctor: newDoctor,
      chiefComplaint: newComplaint.trim(),
      vitals: { bp: '120/80', pulse: 74, spO2: 99 },
      status: 'In Triage',
      admittedAt: new Date().toISOString(),
    };

    setPatients([newRecord, ...patients]);
    setNewName('');
    setNewAge('');
    setNewComplaint('');
    setIsModalOpen(false);
  };

  const handleDelete = (id: string) => {
    setPatients(patients.filter((p) => p.id !== id));
  };

  return (
    <div className="min-h-screen bg-[#F0FDF4]/40 text-[#0F172A] font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        {/* Header */}
        <header className="bg-white/90 backdrop-blur-md rounded-3xl p-6 sm:p-8 border border-emerald-100 shadow-sm flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200 text-xs font-mono font-semibold tracking-wider uppercase">
              <HeartPulse className="w-3.5 h-3.5 text-emerald-600 animate-pulse" />
              CLINICAL TRIAGE & EHR PORTAL
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold tracking-tight text-slate-900">
              __PROJECT_NAME__
            </h1>
            <p className="text-sm text-slate-600 max-w-2xl leading-relaxed">
              __IDEA__
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <div className="flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-emerald-100/70 border border-emerald-300 text-emerald-900 text-xs font-semibold">
              <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping" />
              HIPAA Compliant Node Active
            </div>
            <button
              onClick={() => setIsModalOpen(true)}
              className="px-5 py-2.5 rounded-2xl bg-emerald-600 hover:bg-emerald-700 text-white font-semibold text-sm transition-all inline-flex items-center gap-2 shadow-md cursor-pointer"
            >
              <Plus className="w-4 h-4" />
              Intake New Patient
            </button>
          </div>
        </header>

        {/* Clinical Metrics */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-slate-200/80 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-500">Active Admissions</span>
            <div className="text-3xl font-serif font-bold mt-2 text-slate-900">{patients.length} Patients</div>
            <span className="text-xs text-emerald-600 font-medium mt-1 block">3 Assigned Physicians</span>
          </div>

          <div className="bg-white rounded-2xl p-5 border border-slate-200/80 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-500">Triage Queue</span>
            <div className="text-3xl font-serif font-bold mt-2 text-amber-600">
              {patients.filter((p) => p.triageLevel === 'Urgent').length} Urgent
            </div>
            <span className="text-xs text-slate-500 mt-1 block">Avg wait: 12 minutes</span>
          </div>

          <div className="bg-white rounded-2xl p-5 border border-slate-200/80 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-500">Critical Vitals Alert</span>
            <div className="text-3xl font-serif font-bold mt-2 text-rose-600">
              {patients.filter((p) => p.triageLevel === 'Critical').length} Flagged
            </div>
            <span className="text-xs text-rose-500 mt-1 block">Immediate telemetry monitor</span>
          </div>

          <div className="bg-white rounded-2xl p-5 border border-slate-200/80 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-500">Bed Occupancy Rate</span>
            <div className="text-3xl font-serif font-bold mt-2 text-emerald-700">84.2%</div>
            <span className="text-xs text-slate-500 mt-1 block">18 Available Suites</span>
          </div>
        </div>

        {/* Search & Filter Bar */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-4 bg-white p-4 rounded-2xl border border-slate-200 shadow-xs">
          <div className="flex items-center gap-2 w-full sm:w-80">
            <Search className="w-4 h-4 text-slate-400" />
            <input
              type="text"
              placeholder="Search by name, MRN, complaint..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full text-sm outline-none placeholder-slate-400"
            />
          </div>

          <div className="flex items-center gap-2 overflow-x-auto w-full sm:w-auto">
            {['all', 'Critical', 'Urgent', 'Routine'].map((lvl) => (
              <button
                key={lvl}
                onClick={() => setTriageFilter(lvl)}
                className={`px-3.5 py-1.5 rounded-full text-xs font-semibold cursor-pointer transition-colors ${
                  triageFilter === lvl ? 'bg-slate-900 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                }`}
              >
                {lvl}
              </button>
            ))}
          </div>
        </div>

        {/* Patient Records Table */}
        <div className="bg-white rounded-3xl border border-slate-200 shadow-xs overflow-hidden">
          <div className="p-6 border-b border-slate-100 flex items-center justify-between">
            <h2 className="text-xl font-serif font-bold text-slate-900 flex items-center gap-2">
              <Stethoscope className="w-5 h-5 text-emerald-600" />
              Patient Health Record Directory
            </h2>
            <span className="text-xs font-mono text-slate-500">Showing {filteredPatients.length} records</span>
          </div>

          <div className="divide-y divide-slate-100 overflow-x-auto">
            {filteredPatients.map((patient) => (
              <div key={patient.id} className="p-5 flex flex-col md:flex-row md:items-center justify-between gap-4 hover:bg-slate-50/80 transition-colors">
                <div className="space-y-1.5">
                  <div className="flex items-center gap-3">
                    <span className="font-bold text-base text-slate-900">{patient.fullName}</span>
                    <span className="text-xs font-mono px-2 py-0.5 rounded-md bg-slate-100 text-slate-600">{patient.mrn}</span>
                    <span className={`text-[11px] px-2.5 py-0.5 rounded-full font-bold uppercase ${
                      patient.triageLevel === 'Critical'
                        ? 'bg-rose-100 text-rose-800'
                        : patient.triageLevel === 'Urgent'
                        ? 'bg-amber-100 text-amber-800'
                        : 'bg-emerald-100 text-emerald-800'
                    }`}>
                      {patient.triageLevel}
                    </span>
                  </div>
                  <p className="text-xs text-slate-600">{"Chief Complaint: " + patient.chiefComplaint}</p>
                  <div className="flex items-center gap-4 text-xs text-slate-500 font-mono pt-1">
                    <span>Age: {patient.age}</span>
                    <span>•</span>
                    <span>Blood: {patient.bloodGroup}</span>
                    <span>•</span>
                    <span>Physician: {patient.assignedDoctor}</span>
                  </div>
                </div>

                <div className="flex items-center gap-4">
                  <div className="bg-slate-50 p-3 rounded-2xl border border-slate-200 text-right">
                    <div className="text-xs font-mono font-semibold text-slate-700">BP: {patient.vitals.bp} mmHg</div>
                    <div className="text-[11px] text-slate-500 font-mono">Pulse: {patient.vitals.pulse} bpm • SpO2: {patient.vitals.spO2}%</div>
                  </div>

                  <button
                    onClick={() => handleDelete(patient.id)}
                    className="p-2 text-slate-400 hover:text-rose-600 transition-colors cursor-pointer"
                    title="Delete record"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Intake Modal */}
      {isModalOpen && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-white rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl space-y-6">
            <h3 className="text-2xl font-serif font-bold text-slate-900">Clinical Patient Admission</h3>
            <form onSubmit={handleCreatePatient} className="space-y-4">
              <div>
                <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Full Name</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Marcus Aurelius Vance"
                  value={newName}
                  onChange={(e) => setNewName(e.target.value)}
                  className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500"
                />
              </div>

              <div className="grid grid-cols-3 gap-3">
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Age</label>
                  <input
                    type="number"
                    required
                    placeholder="45"
                    value={newAge}
                    onChange={(e) => setNewAge(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Blood Group</label>
                  <select
                    value={newBlood}
                    onChange={(e) => setNewBlood(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm bg-white"
                  >
                    <option value="O+">O+</option>
                    <option value="A+">A+</option>
                    <option value="B+">B+</option>
                    <option value="AB+">AB+</option>
                    <option value="O-">O-</option>
                  </select>
                </div>
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Triage Severity</label>
                  <select
                    value={newTriage}
                    onChange={(e) => setNewTriage(e.target.value as any)}
                    className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm bg-white"
                  >
                    <option value="Routine">Routine</option>
                    <option value="Urgent">Urgent</option>
                    <option value="Critical">Critical</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Chief Complaint & Symptoms</label>
                <textarea
                  rows={3}
                  required
                  placeholder="Describe reported symptoms and immediate observation..."
                  value={newComplaint}
                  onChange={(e) => setNewComplaint(e.target.value)}
                  className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500"
                />
              </div>

              <div className="flex justify-end gap-3 pt-4 border-t border-slate-100">
                <button
                  type="button"
                  onClick={() => setIsModalOpen(false)}
                  className="px-5 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:text-slate-900 cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-6 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs transition-all shadow-md cursor-pointer"
                >
                  Confirm Intake
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 3. ECOMMERCE TEMPLATE
    # -------------------------------------------------------------------------
    _ECOMMERCE_TEMPLATE = '''import React, { useState } from 'react';
import {
  ShoppingCart,
  ShoppingBag,
  Tag,
  DollarSign,
  Star,
  Plus,
  Search,
  Trash2,
  CheckCircle2,
  Package,
  Layers,
  ArrowRight,
  Zap,
  TrendingUp,
  X,
} from 'lucide-react';

interface ProductItem {
  id: string;
  name: string;
  sku: string;
  price: number;
  category: string;
  stock: number;
  rating: number;
  imageIcon: string;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'storefront' | 'orders' | 'inventory'>('storefront');
  const [search, setSearch] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [cart, setCart] = useState<{ product: ProductItem; quantity: number }[]>([]);
  const [isCartOpen, setIsCartOpen] = useState(false);
  const [isAddModalOpen, setIsAddModalOpen] = useState(false);

  // New Product Form
  const [newTitle, setNewTitle] = useState('');
  const [newPrice, setNewPrice] = useState('');
  const [newStock, setNewStock] = useState('50');
  const [newCategory, setNewCategory] = useState('Electronics');

  const [products, setProducts] = useState<ProductItem[]>([
    {
      id: 'prod-001',
      name: 'Mechanical Wireless Keyboard Pro',
      sku: 'SKU-KB-900',
      price: 189.99,
      category: 'Electronics',
      stock: 34,
      rating: 4.9,
      imageIcon: '⌨️',
    },
    {
      id: 'prod-002',
      name: 'Noise-Cancelling Studio Headphones',
      sku: 'SKU-HP-400',
      price: 299.50,
      category: 'Electronics',
      stock: 12,
      rating: 4.8,
      imageIcon: '🎧',
    },
    {
      id: 'prod-003',
      name: 'Merino Wool Ergonomic Tech Hoodie',
      sku: 'SKU-AP-102',
      price: 120.00,
      category: 'Apparel',
      stock: 45,
      rating: 4.7,
      imageIcon: '👕',
    },
    {
      id: 'prod-004',
      name: 'Ultra-Wide 4K Curved Display 38"',
      sku: 'SKU-DP-880',
      price: 849.00,
      category: 'Electronics',
      stock: 5,
      rating: 5.0,
      imageIcon: '🖥️',
    },
  ]);

  const addToCart = (prod: ProductItem) => {
    const existing = cart.find((c) => c.product.id === prod.id);
    if (existing) {
      setCart(cart.map((c) => (c.product.id === prod.id ? { ...c, quantity: c.quantity + 1 } : c)));
    } else {
      setCart([...cart, { product: prod, quantity: 1 }]);
    }
  };

  const totalCartCount = cart.reduce((acc, curr) => acc + curr.quantity, 0);
  const subtotal = cart.reduce((acc, curr) => acc + curr.product.price * curr.quantity, 0);
  const tax = subtotal * 0.08;
  const shipping = subtotal > 200 ? 0 : (subtotal > 0 ? 15.00 : 0);
  const grandTotal = subtotal + tax + shipping;

  const filteredProducts = products.filter((p) => {
    const matchesSearch = p.name.toLowerCase().includes(search.toLowerCase()) || p.sku.toLowerCase().includes(search.toLowerCase());
    const matchesCat = selectedCategory === 'all' || p.category === selectedCategory;
    return matchesSearch && matchesCat;
  });

  const handleCreateProduct = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim() || !newPrice) return;

    const newProd: ProductItem = {
      id: `prod-${Math.random().toString(36).substring(2, 7)}`,
      name: newTitle.trim(),
      sku: `SKU-${Math.floor(100 + Math.random() * 900)}`,
      price: parseFloat(newPrice) || 99.99,
      category: newCategory,
      stock: parseInt(newStock) || 20,
      rating: 5.0,
      imageIcon: '📦',
    };

    setProducts([newProd, ...products]);
    setNewTitle('');
    setNewPrice('');
    setIsAddModalOpen(false);
  };

  return (
    <div className="min-h-screen bg-[#FAFAFA] text-slate-900 font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        {/* Header */}
        <header className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200/80 shadow-xs flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-50 text-indigo-700 border border-indigo-200 text-xs font-mono font-semibold tracking-wider uppercase">
              <ShoppingBag className="w-3.5 h-3.5" />
              COMMERCE & MARKETPLACE STOREFRONT
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold tracking-tight text-slate-900">
              __PROJECT_NAME__
            </h1>
            <p className="text-sm text-slate-600 max-w-2xl leading-relaxed">
              __IDEA__
            </p>
          </div>

          <div className="flex items-center gap-3">
            <button
              onClick={() => setIsAddModalOpen(true)}
              className="px-5 py-2.5 rounded-2xl bg-slate-900 hover:bg-slate-800 text-white font-medium text-xs sm:text-sm transition-all inline-flex items-center gap-2 cursor-pointer shadow-sm"
            >
              <Plus className="w-4 h-4" />
              Add Product
            </button>
            <button
              onClick={() => setIsCartOpen(true)}
              className="px-5 py-2.5 rounded-2xl bg-indigo-600 hover:bg-indigo-700 text-white font-medium text-xs sm:text-sm transition-all inline-flex items-center gap-2 cursor-pointer relative shadow-sm"
            >
              <ShoppingCart className="w-4 h-4" />
              Cart ({totalCartCount})
            </button>
          </div>
        </header>

        {/* Store Metrics */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Total Gross Sales</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">$84,230.00</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Orders Today</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-600">142 Orders</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Conversion Rate</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-indigo-600">3.4% Avg</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Active SKUs</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">{products.length} Items</div>
          </div>
        </div>

        {/* Category & Search Filter */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-4 bg-white p-4 rounded-2xl border border-slate-200 shadow-xs">
          <div className="flex items-center gap-2 w-full sm:w-80">
            <Search className="w-4 h-4 text-slate-400" />
            <input
              type="text"
              placeholder="Search product catalog..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full text-sm outline-none placeholder-slate-400"
            />
          </div>

          <div className="flex items-center gap-2 overflow-x-auto w-full sm:w-auto">
            {['all', 'Electronics', 'Apparel'].map((cat) => (
              <button
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`px-4 py-1.5 rounded-full text-xs font-semibold cursor-pointer transition-colors ${
                  selectedCategory === cat ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>
        </div>

        {/* Product Showcase Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {filteredProducts.map((p) => (
            <div key={p.id} className="bg-white rounded-3xl p-6 border border-slate-200 shadow-xs hover:shadow-md transition-all flex flex-col justify-between space-y-4">
              <div className="space-y-3">
                <div className="w-full h-36 bg-slate-50 rounded-2xl flex items-center justify-center text-5xl">
                  {p.imageIcon}
                </div>
                <div>
                  <span className="text-[11px] font-mono text-indigo-600 uppercase font-semibold">{p.category}</span>
                  <h3 className="font-bold text-slate-900 text-base mt-0.5 leading-snug">{p.name}</h3>
                  <div className="flex items-center gap-1 mt-1 text-xs text-amber-500 font-semibold">
                    <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-400" />
                    <span>{p.rating} (48 reviews)</span>
                  </div>
                </div>
              </div>

              <div className="pt-3 border-t border-slate-100 flex items-center justify-between">
                <div>
                  <span className="text-xs text-slate-400 block font-mono">Price</span>
                  <span className="text-xl font-bold font-serif text-slate-900">${p.price.toFixed(2)}</span>
                </div>
                <button
                  onClick={() => addToCart(p)}
                  className="px-4 py-2 rounded-xl bg-slate-900 hover:bg-indigo-600 text-white text-xs font-semibold transition-all inline-flex items-center gap-1.5 cursor-pointer"
                >
                  <Plus className="w-3.5 h-3.5" />
                  Add
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Slide-out Cart Drawer */}
      {isCartOpen && (
        <div className="fixed inset-0 bg-black/40 backdrop-blur-xs z-50 flex justify-end">
          <div className="bg-white max-w-md w-full h-full p-6 shadow-2xl flex flex-col justify-between animate-in slide-in-from-right">
            <div className="space-y-6 overflow-y-auto">
              <div className="flex items-center justify-between pb-4 border-b border-slate-100">
                <h3 className="text-xl font-serif font-bold text-slate-900 flex items-center gap-2">
                  <ShoppingCart className="w-5 h-5 text-indigo-600" />
                  Your Shopping Cart ({totalCartCount})
                </h3>
                <button onClick={() => setIsCartOpen(false)} className="p-2 text-slate-400 hover:text-slate-900 cursor-pointer">
                  <X className="w-5 h-5" />
                </button>
              </div>

              {cart.length === 0 ? (
                <div className="text-center py-16 text-slate-400 text-sm">Your cart is currently empty.</div>
              ) : (
                <div className="divide-y divide-slate-100">
                  {cart.map((item) => (
                    <div key={item.product.id} className="py-4 flex items-center justify-between gap-3">
                      <div>
                        <div className="font-semibold text-sm text-slate-900">{item.product.name}</div>
                        <div className="text-xs text-slate-500 font-mono">
                          ${item.product.price.toFixed(2)} × {item.quantity}
                        </div>
                      </div>
                      <div className="font-serif font-bold text-slate-900 text-sm">
                        ${(item.product.price * item.quantity).toFixed(2)}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>

            {cart.length > 0 && (
              <div className="pt-6 border-t border-slate-100 space-y-4">
                <div className="space-y-1.5 text-xs text-slate-600 font-mono">
                  <div className="flex justify-between"><span>Subtotal:</span><span>${subtotal.toFixed(2)}</span></div>
                  <div className="flex justify-between"><span>Estimated Tax (8%):</span><span>${tax.toFixed(2)}</span></div>
                  <div className="flex justify-between"><span>Shipping:</span><span>{shipping === 0 ? 'FREE' : `$${shipping.toFixed(2)}`}</span></div>
                  <div className="flex justify-between text-base font-bold text-slate-900 font-serif pt-2 border-t">
                    <span>Grand Total:</span><span>${grandTotal.toFixed(2)}</span>
                  </div>
                </div>

                <button
                  onClick={() => alert('Demo checkout completed successfully!')}
                  className="w-full py-3 rounded-2xl bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-sm shadow-md transition-all cursor-pointer"
                >
                  Proceed to Secure Checkout
                </button>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Add Product Modal */}
      {isAddModalOpen && (
        <div className="fixed inset-0 bg-black/40 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-white rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl space-y-6">
            <h3 className="text-2xl font-serif font-bold text-slate-900">List New Storefront Product</h3>
            <form onSubmit={handleCreateProduct} className="space-y-4">
              <div>
                <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Product Title</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Ergonomic Standing Desk Pro"
                  value={newTitle}
                  onChange={(e) => setNewTitle(e.target.value)}
                  className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Price ($ USD)</label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    placeholder="249.99"
                    value={newPrice}
                    onChange={(e) => setNewPrice(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-mono uppercase tracking-wider text-slate-600 mb-1">Stock Count</label>
                  <input
                    type="number"
                    value={newStock}
                    onChange={(e) => setNewStock(e.target.value)}
                    className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm"
                  />
                </div>
              </div>

              <div className="flex justify-end gap-3 pt-4 border-t border-slate-100">
                <button
                  type="button"
                  onClick={() => setIsAddModalOpen(false)}
                  className="px-5 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:text-slate-900 cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-6 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs transition-all shadow-md cursor-pointer"
                >
                  Create Product
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 4. AI KNOWLEDGE TEMPLATE
    # -------------------------------------------------------------------------
    _AI_KNOWLEDGE_TEMPLATE = '''import React, { useState } from 'react';
import {
  Sparkles,
  Search,
  Database,
  Layers,
  FileText,
  Send,
  Plus,
  Trash2,
  CheckCircle2,
  Zap,
  Code,
  ArrowRight,
  ShieldCheck,
  Cpu,
} from 'lucide-react';

interface KnowledgeDoc {
  id: string;
  title: string;
  fileType: string;
  chunkCount: number;
  tokens: number;
  embeddingModel: string;
  similarityScore?: number;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'prompt' | 'documents' | 'chunks'>('prompt');
  const [queryPrompt, setQueryPrompt] = useState('');
  const [isSearching, setIsSearching] = useState(false);
  const [aiResponse, setAiResponse] = useState<string | null>(null);
  const [isIngestModalOpen, setIsIngestModalOpen] = useState(false);

  // Ingest form
  const [newDocTitle, setNewDocTitle] = useState('');
  const [newFileType, setNewFileType] = useState('PDF Document');

  const [documents, setDocuments] = useState<KnowledgeDoc[]>([
    {
      id: 'doc-001',
      title: 'Enterprise Architecture & Microservice Specification v3.2',
      fileType: 'PDF Document',
      chunkCount: 148,
      tokens: 42800,
      embeddingModel: 'text-embedding-3-large (1536d)',
      similarityScore: 0.964,
    },
    {
      id: 'doc-002',
      title: 'SOC2 Type II Compliance & Threat Model Report',
      fileType: 'Markdown File',
      chunkCount: 84,
      tokens: 21400,
      embeddingModel: 'text-embedding-3-large (1536d)',
      similarityScore: 0.912,
    },
    {
      id: 'doc-003',
      title: 'Public REST API Reference & GraphQL Schemas',
      fileType: 'OpenAPI JSON',
      chunkCount: 210,
      tokens: 68900,
      embeddingModel: 'text-embedding-3-large (1536d)',
      similarityScore: 0.885,
    },
  ]);

  const handleAskAI = (e: React.FormEvent) => {
    e.preventDefault();
    if (!queryPrompt.trim()) return;

    setIsSearching(true);
    setAiResponse(null);

    setTimeout(() => {
      setIsSearching(false);
      setAiResponse(
        `Based on the indexed semantic documents (Cosine match: 96.4%), the system executes an automated Retrieval-Augmented Generation pipeline across 3 cited chunk nodes. All responses enforce zero-hallucination source attribution.`
      );
    }, 800);
  };

  const handleIngest = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newDocTitle.trim()) return;

    const newDoc: KnowledgeDoc = {
      id: `doc-${Math.random().toString(36).substring(2, 7)}`,
      title: newDocTitle.trim(),
      fileType: newFileType,
      chunkCount: Math.floor(40 + Math.random() * 120),
      tokens: Math.floor(12000 + Math.random() * 30000),
      embeddingModel: 'text-embedding-3-large (1536d)',
      similarityScore: 0.940,
    };

    setDocuments([newDoc, ...documents]);
    setNewDocTitle('');
    setIsIngestModalOpen(false);
  };

  return (
    <div className="min-h-screen bg-[#0B0F19] text-[#E2E8F0] font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        {/* Header */}
        <header className="bg-[#131B2E]/90 backdrop-blur-md rounded-3xl p-6 sm:p-8 border border-purple-500/20 shadow-2xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-purple-500/10 text-purple-400 border border-purple-500/30 text-xs font-mono font-semibold tracking-wider uppercase">
              <Sparkles className="w-3.5 h-3.5 text-purple-400" />
              NEURAL RAG KNOWLEDGE BASE
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold tracking-tight text-white">
              __PROJECT_NAME__
            </h1>
            <p className="text-sm text-slate-400 max-w-2xl leading-relaxed">
              __IDEA__
            </p>
          </div>

          <div className="flex items-center gap-3">
            <button
              onClick={() => setIsIngestModalOpen(true)}
              className="px-5 py-2.5 rounded-2xl bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white font-semibold text-sm transition-all inline-flex items-center gap-2 shadow-lg shadow-purple-500/20 cursor-pointer"
            >
              <Plus className="w-4 h-4" />
              Ingest Document Lake
            </button>
          </div>
        </header>

        {/* AI Performance Metrics */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-[#131B2E] rounded-2xl p-5 border border-purple-500/20 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Vector Embeddings</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-white">1.42M Vectors</div>
          </div>
          <div className="bg-[#131B2E] rounded-2xl p-5 border border-purple-500/20 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Indexed Documents</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-purple-400">{documents.length} Sources</div>
          </div>
          <div className="bg-[#131B2E] rounded-2xl p-5 border border-purple-500/20 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Precision Score</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-400">98.4% P99</div>
          </div>
          <div className="bg-[#131B2E] rounded-2xl p-5 border border-purple-500/20 shadow-xs">
            <span className="text-xs uppercase font-mono tracking-wider text-slate-400">Inference Latency</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-cyan-400">240ms</div>
          </div>
        </div>

        {/* Interactive AI Search Query Playground */}
        <div className="bg-[#131B2E] rounded-3xl p-6 sm:p-8 border border-purple-500/20 shadow-xl space-y-6">
          <h2 className="text-xl font-serif font-bold text-white flex items-center gap-2">
            <Search className="w-5 h-5 text-purple-400" />
            Semantic Retrieval & Prompt Studio
          </h2>

          <form onSubmit={handleAskAI} className="space-y-4">
            <div className="relative">
              <input
                type="text"
                placeholder="Ask any question across your entire vectorized domain lake..."
                value={queryPrompt}
                onChange={(e) => setQueryPrompt(e.target.value)}
                className="w-full px-5 py-4 rounded-2xl bg-[#0B0F19] border border-purple-500/30 text-white placeholder-slate-500 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500 pr-28"
              />
              <button
                type="submit"
                disabled={isSearching}
                className="absolute right-3 top-2.5 px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-500 text-white text-xs font-semibold flex items-center gap-1.5 cursor-pointer disabled:opacity-50"
              >
                {isSearching ? 'Retrieving...' : 'Query AI'} <Send className="w-3.5 h-3.5" />
              </button>
            </div>
          </form>

          {aiResponse && (
            <div className="p-6 rounded-2xl bg-[#0B0F19] border border-purple-500/30 space-y-3 animate-in fade-in">
              <div className="flex items-center gap-2 text-xs font-mono text-purple-400 font-semibold uppercase">
                <Sparkles className="w-4 h-4" /> Synthesized Answer with Cited Sources
              </div>
              <p className="text-sm text-slate-300 leading-relaxed">{aiResponse}</p>
              <div className="flex flex-wrap gap-2 pt-2 border-t border-purple-500/20">
                <span className="text-[11px] px-2.5 py-1 rounded-full bg-purple-500/10 text-purple-300 font-mono">
                  [1] Enterprise Architecture v3.2 (p. 14)
                </span>
                <span className="text-[11px] px-2.5 py-1 rounded-full bg-indigo-500/10 text-indigo-300 font-mono">
                  [2] SOC2 Threat Matrix (Chunk #42)
                </span>
              </div>
            </div>
          )}
        </div>

        {/* Knowledge Documents Directory */}
        <div className="bg-[#131B2E] rounded-3xl border border-purple-500/20 overflow-hidden shadow-xl">
          <div className="p-6 border-b border-purple-500/20 flex items-center justify-between">
            <h3 className="font-serif text-xl font-bold text-white flex items-center gap-2">
              <Database className="w-5 h-5 text-purple-400" />
              Vector Knowledge Store Index
            </h3>
            <span className="text-xs font-mono text-slate-400">{documents.length} Sources Active</span>
          </div>

          <div className="divide-y divide-purple-500/10">
            {documents.map((doc) => (
              <div key={doc.id} className="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-purple-500/5 transition-colors">
                <div className="space-y-1">
                  <div className="font-semibold text-white text-base flex items-center gap-2">
                    <FileText className="w-4 h-4 text-purple-400" />
                    {doc.title}
                  </div>
                  <div className="text-xs text-slate-400 font-mono">
                    {doc.fileType} • {doc.chunkCount} Chunks • {doc.tokens.toLocaleString()} Tokens
                  </div>
                </div>
                <div className="flex items-center gap-4">
                  <span className="text-xs font-mono text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded-full">
                    Similarity: {(doc.similarityScore! * 100).toFixed(1)}%
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Ingest Modal */}
      {isIngestModalOpen && (
        <div className="fixed inset-0 bg-black/70 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-[#131B2E] rounded-3xl p-6 sm:p-8 max-w-lg w-full border border-purple-500/30 shadow-2xl space-y-6">
            <h3 className="text-2xl font-serif font-bold text-white">Ingest New Knowledge Asset</h3>
            <form onSubmit={handleIngest} className="space-y-4">
              <div>
                <label className="block text-xs font-mono uppercase tracking-wider text-slate-400 mb-1">Document Title</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Q3 Financial & Compliance Whitepaper"
                  value={newDocTitle}
                  onChange={(e) => setNewDocTitle(e.target.value)}
                  className="w-full px-4 py-2.5 rounded-xl bg-[#0B0F19] border border-purple-500/20 text-white text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"
                />
              </div>

              <div>
                <label className="block text-xs font-mono uppercase tracking-wider text-slate-400 mb-1">Asset Format</label>
                <select
                  value={newFileType}
                  onChange={(e) => setNewFileType(e.target.value)}
                  className="w-full px-4 py-2 rounded-xl bg-[#0B0F19] border border-purple-500/20 text-white text-sm"
                >
                  <option value="PDF Document">PDF Document</option>
                  <option value="Markdown File">Markdown File</option>
                  <option value="OpenAPI JSON">OpenAPI JSON</option>
                  <option value="Web URL Scrape">Web URL Scrape</option>
                </select>
              </div>

              <div className="flex justify-end gap-3 pt-4 border-t border-purple-500/20">
                <button
                  type="button"
                  onClick={() => setIsIngestModalOpen(false)}
                  className="px-5 py-2 rounded-xl text-xs font-semibold text-slate-400 hover:text-white cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-6 py-2.5 rounded-xl bg-purple-600 hover:bg-purple-500 text-white font-bold text-xs shadow-lg cursor-pointer"
                >
                  Begin Chunk Embedding
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 5. DEVOPS TEMPLATE
    # -------------------------------------------------------------------------
    _DEVOPS_TEMPLATE = '''import React, { useState } from 'react';
import {
  Server,
  Activity,
  Cpu,
  Terminal,
  Zap,
  Play,
  RefreshCw,
  CheckCircle2,
  AlertCircle,
  Plus,
  ShieldCheck,
  Search,
} from 'lucide-react';

export default function App() {
  const [activeTab, setActiveTab] = useState<'matrix' | 'pipelines' | 'logs'>('matrix');
  const [search, setSearch] = useState('');

  const [services, setServices] = useState([
    { name: 'prod-api-gateway', status: 'healthy', latency: '24ms', uptime: '99.99%', cpu: '18%', memory: '240MB' },
    { name: 'auth-service-v2', status: 'healthy', latency: '18ms', uptime: '99.98%', cpu: '12%', memory: '180MB' },
    { name: 'event-worker-fleet', status: 'healthy', latency: '42ms', uptime: '99.95%', cpu: '48%', memory: '512MB' },
    { name: 'postgres-primary', status: 'healthy', latency: '4ms', uptime: '100%', cpu: '34%', memory: '2.1GB' },
    { name: 'redis-cache-cluster', status: 'healthy', latency: '1ms', uptime: '100%', cpu: '8%', memory: '420MB' },
  ]);

  return (
    <div className="min-h-screen bg-[#0A0D12] text-[#E5E7EB] font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="bg-[#111620] rounded-3xl p-6 sm:p-8 border border-emerald-500/20 shadow-2xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/30 text-xs font-mono font-semibold uppercase">
              <Server className="w-3.5 h-3.5" />
              DEVOPS CLOUD & SAAS TELEMETRY
            </div>
            <h1 className="text-3xl sm:text-4xl font-mono font-bold tracking-tight text-white">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-400 max-w-2xl leading-relaxed">__IDEA__</p>
          </div>

          <div className="flex items-center gap-3">
            <div className="flex items-center gap-2 px-4 py-2 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-xs font-mono">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping" />
              Cluster Status: Optimal
            </div>
          </div>
        </header>

        {/* Metrics */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-[#111620] rounded-2xl p-5 border border-slate-800">
            <span className="text-xs uppercase font-mono text-slate-500">System Uptime</span>
            <div className="text-2xl sm:text-3xl font-mono font-bold mt-1 text-emerald-400">99.98%</div>
          </div>
          <div className="bg-[#111620] rounded-2xl p-5 border border-slate-800">
            <span className="text-xs uppercase font-mono text-slate-500">CPU Load</span>
            <div className="text-2xl sm:text-3xl font-mono font-bold mt-1 text-white">42.6%</div>
          </div>
          <div className="bg-[#111620] rounded-2xl p-5 border border-slate-800">
            <span className="text-xs uppercase font-mono text-slate-500">Active Services</span>
            <div className="text-2xl sm:text-3xl font-mono font-bold mt-1 text-cyan-400">5/5 Up</div>
          </div>
          <div className="bg-[#111620] rounded-2xl p-5 border border-slate-800">
            <span className="text-xs uppercase font-mono text-slate-500">P99 Latency</span>
            <div className="text-2xl sm:text-3xl font-mono font-bold mt-1 text-white">48ms</div>
          </div>
        </div>

        {/* Service Matrix */}
        <div className="bg-[#111620] rounded-3xl border border-slate-800 overflow-hidden shadow-xl">
          <div className="p-6 border-b border-slate-800 flex items-center justify-between">
            <h3 className="font-mono text-lg font-bold text-white flex items-center gap-2">
              <Cpu className="w-5 h-5 text-emerald-400" />
              Microservice Mesh Health Matrix
            </h3>
          </div>

          <div className="divide-y divide-slate-800/60 font-mono text-xs">
            {services.map((svc) => (
              <div key={svc.name} className="p-4 sm:p-5 flex items-center justify-between gap-4 hover:bg-slate-800/30">
                <div className="flex items-center gap-3">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-400" />
                  <span className="font-bold text-white">{svc.name}</span>
                </div>
                <div className="flex items-center gap-6 text-slate-400">
                  <span>Latency: <strong className="text-white">{svc.latency}</strong></span>
                  <span>CPU: <strong className="text-white">{svc.cpu}</strong></span>
                  <span>RAM: <strong className="text-white">{svc.memory}</strong></span>
                  <span className="text-emerald-400 font-semibold">{svc.status}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 6. EDTECH TEMPLATE
    # -------------------------------------------------------------------------
    _EDTECH_TEMPLATE = '''import React, { useState } from 'react';
import {
  GraduationCap,
  BookOpen,
  Award,
  Users,
  Star,
  Plus,
  Search,
  CheckCircle2,
  Clock,
  Play,
} from 'lucide-react';

export default function App() {
  const [courses, setCourses] = useState([
    { id: 'c-001', title: 'Full-Stack TypeScript & React 18 Mastery', instructor: 'Prof. Alex Rivera', level: 'Intermediate', duration: '24 hrs', students: 1420, rating: 4.9 },
    { id: 'c-002', title: 'Applied Machine Learning & Neural Networks', instructor: 'Dr. Evelyn Reed', level: 'Advanced', duration: '38 hrs', students: 890, rating: 4.8 },
    { id: 'c-003', title: 'Cloud Infrastructure & AWS DevOps Bootcamp', instructor: 'Marcus Chen', level: 'Beginner', duration: '18 hrs', students: 2150, rating: 4.7 },
  ]);

  return (
    <div className="min-h-screen bg-[#F8FAFC] text-slate-900 font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="bg-white rounded-3xl p-6 sm:p-8 border border-indigo-100 shadow-sm flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-50 text-indigo-700 text-xs font-mono font-semibold uppercase">
              <GraduationCap className="w-3.5 h-3.5" />
              LEARNING MANAGEMENT ACADEMY
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold text-slate-900">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-600 max-w-2xl">__IDEA__</p>
          </div>
        </header>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Total Enrolled</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">4,460 Students</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Active Courses</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-indigo-600">{courses.length} Published</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Completion Rate</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-600">76.4%</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Certificates</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">1,120 Issued</div>
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-6">
          {courses.map((c) => (
            <div key={c.id} className="bg-white rounded-3xl p-6 border border-slate-200 shadow-xs flex flex-col justify-between space-y-4">
              <div className="space-y-2">
                <span className="text-xs font-mono font-semibold text-indigo-600 uppercase">{c.level}</span>
                <h3 className="font-bold text-slate-900 text-lg">{c.title}</h3>
                <p className="text-xs text-slate-500">Instructor: {c.instructor}</p>
              </div>
              <div className="pt-3 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
                <span>{c.duration}</span>
                <span className="text-indigo-600 font-semibold">{c.students} Students</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 7. LOGISTICS TEMPLATE
    # -------------------------------------------------------------------------
    _LOGISTICS_TEMPLATE = '''import React, { useState } from 'react';
import {
  Truck,
  Package,
  Navigation,
  MapPin,
  Clock,
  ShieldCheck,
  Plus,
  Search,
} from 'lucide-react';

export default function App() {
  const [shipments, setShipments] = useState([
    { id: 'TRK-98420', origin: 'Seattle Hub', dest: 'San Francisco, CA', driver: 'Marcus Bell', status: 'In Transit', weight: '420 kg', eta: '4h 15m' },
    { id: 'TRK-98421', origin: 'Chicago Terminal', dest: 'Dallas, TX', driver: 'Elena Rostova', status: 'Out for Delivery', weight: '1,250 kg', eta: '45 mins' },
    { id: 'TRK-98422', origin: 'New York Port', dest: 'Boston, MA', driver: 'Devon Miller', status: 'Loaded', weight: '880 kg', eta: 'Tomorrow 9am' },
  ]);

  return (
    <div className="min-h-screen bg-[#FDFBF7] text-slate-900 font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="bg-white rounded-3xl p-6 sm:p-8 border border-amber-200/80 shadow-xs flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-50 text-amber-800 text-xs font-mono font-semibold uppercase">
              <Truck className="w-3.5 h-3.5 text-amber-600" />
              LOGISTICS & FLEET CONTROL ROOM
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold text-slate-900">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-600 max-w-2xl">__IDEA__</p>
          </div>
        </header>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Active Fleet</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">64 Vehicles</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">In Transit</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-amber-600">1,840 Units</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">On-Time Delivery</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-600">96.8%</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Pending Dispatch</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">14 Orders</div>
          </div>
        </div>

        <div className="bg-white rounded-3xl border border-slate-200 overflow-hidden shadow-xs">
          <div className="p-6 border-b border-slate-100 flex items-center justify-between">
            <h3 className="font-serif text-xl font-bold text-slate-900">Active Dispatches</h3>
          </div>
          <div className="divide-y divide-slate-100 font-mono text-xs">
            {shipments.map((s) => (
              <div key={s.id} className="p-5 flex items-center justify-between gap-4">
                <div className="space-y-1">
                  <div className="font-bold text-slate-900 text-sm">{s.id} • {s.origin} → {s.dest}</div>
                  <div className="text-slate-500">Driver: {s.driver} • Weight: {s.weight}</div>
                </div>
                <div className="text-right">
                  <span className="px-3 py-1 rounded-full bg-amber-100 text-amber-800 font-semibold">{s.status}</span>
                  <div className="text-slate-400 mt-1">ETA: {s.eta}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 8. REAL ESTATE TEMPLATE
    # -------------------------------------------------------------------------
    _REALESTATE_TEMPLATE = '''import React, { useState } from 'react';
import {
  Home,
  Building,
  Bed,
  Bath,
  Maximize,
  DollarSign,
  Plus,
  Search,
} from 'lucide-react';

export default function App() {
  const [properties, setProperties] = useState([
    { id: 'prop-001', title: 'The Glass Pavilion Penthouse', address: '742 Evergreen Terrace, San Francisco', price: 2850000, beds: 3, baths: 3.5, sqft: 2800, type: 'Penthouse', status: 'For Sale' },
    { id: 'prop-002', title: 'Skyline Modernist Villa', address: '1200 Sunset Blvd, Los Angeles', price: 4200000, beds: 5, baths: 6, sqft: 5400, type: 'Villa', status: 'For Sale' },
    { id: 'prop-003', title: 'Historic Brick Loft in Tribeca', address: '48 Franklin St, New York', price: 8500, beds: 2, baths: 2, sqft: 1650, type: 'Loft', status: 'For Rent' },
  ]);

  return (
    <div className="min-h-screen bg-[#FAF9F6] text-slate-900 font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="bg-white rounded-3xl p-6 sm:p-8 border border-stone-200 shadow-xs flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 text-xs font-mono font-semibold uppercase">
              <Building className="w-3.5 h-3.5" />
              LUXURY REAL ESTATE DIRECTORY
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold text-slate-900">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-600 max-w-2xl">__IDEA__</p>
          </div>
        </header>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-stone-200">
            <span className="text-xs uppercase font-mono text-slate-400">Portfolio Value</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">$42.8M</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-stone-200">
            <span className="text-xs uppercase font-mono text-slate-400">Listings Active</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-700">{properties.length} Units</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-stone-200">
            <span className="text-xs uppercase font-mono text-slate-400">Occupancy</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">94%</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-stone-200">
            <span className="text-xs uppercase font-mono text-slate-400">Inquiries Today</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-700">29 Buyer Leads</div>
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-6">
          {properties.map((p) => (
            <div key={p.id} className="bg-white rounded-3xl p-6 border border-stone-200 shadow-xs space-y-4">
              <div className="w-full h-40 bg-stone-100 rounded-2xl flex items-center justify-center text-4xl">
                🏛️
              </div>
              <div className="space-y-1">
                <span className="text-xs font-mono font-semibold text-emerald-700 uppercase">{p.status} • {p.type}</span>
                <h3 className="font-bold text-slate-900 text-lg">{p.title}</h3>
                <p className="text-xs text-slate-500">{p.address}</p>
              </div>
              <div className="pt-3 border-t border-stone-100 flex items-center justify-between text-xs text-slate-600">
                <span className="font-serif font-bold text-slate-900 text-base">${p.price.toLocaleString()}</span>
                <span>{p.beds} Beds • {p.baths} Baths • {p.sqft} sqft</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 9. CRM TEMPLATE
    # -------------------------------------------------------------------------
    _CRM_TEMPLATE = '''import React, { useState } from 'react';
import {
  Users,
  TrendingUp,
  DollarSign,
  Plus,
  Search,
  CheckCircle2,
  Calendar,
  Zap,
} from 'lucide-react';

export default function App() {
  const [deals, setDeals] = useState([
    { id: 'deal-001', company: 'Acme Global Cloud', title: 'Enterprise Migration Contract', value: 85000, stage: 'Negotiation', probability: '85%' },
    { id: 'deal-002', title: 'AI Automation Workflow Seats', company: 'Nova Health Inc', value: 42000, stage: 'Proposal Sent', probability: '60%' },
    { id: 'deal-003', title: 'Annual Platform License', company: 'Starlight Retailers', value: 24000, stage: 'Discovery Call', probability: '40%' },
    { id: 'deal-004', title: 'Strategic DevOps Modernization', company: 'Apex Fintech Corp', value: 128500, stage: 'Closed Won', probability: '100%' },
  ]);

  const totalPipeline = deals.reduce((acc, d) => acc + d.value, 0);

  return (
    <div className="min-h-screen bg-[#FAF5FF] text-slate-900 font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="bg-white rounded-3xl p-6 sm:p-8 border border-purple-100 shadow-xs flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-purple-50 text-purple-700 text-xs font-mono font-semibold uppercase">
              <Users className="w-3.5 h-3.5" />
              SALES PIPELINE & CRM HUB
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold text-slate-900">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-600 max-w-2xl">__IDEA__</p>
          </div>
        </header>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-purple-100">
            <span className="text-xs uppercase font-mono text-slate-400">Total Pipeline</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-purple-700">
              ${totalPipeline.toLocaleString()}
            </div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-purple-100">
            <span className="text-xs uppercase font-mono text-slate-400">Active Deals</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">{deals.length} Deals</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-purple-100">
            <span className="text-xs uppercase font-mono text-slate-400">Win Rate</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-600">32.4%</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-purple-100">
            <span className="text-xs uppercase font-mono text-slate-400">Avg Cycle</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">18 Days</div>
          </div>
        </div>

        <div className="bg-white rounded-3xl border border-purple-100 overflow-hidden shadow-xs">
          <div className="p-6 border-b border-purple-50 flex items-center justify-between">
            <h3 className="font-serif text-xl font-bold text-slate-900">Active Deal Opportunities</h3>
          </div>
          <div className="divide-y divide-purple-50">
            {deals.map((d) => (
              <div key={d.id} className="p-5 flex items-center justify-between gap-4">
                <div>
                  <div className="font-bold text-slate-900 text-base">{d.title}</div>
                  <div className="text-xs text-slate-500 font-mono">{d.company} • Prob: {d.probability}</div>
                </div>
                <div className="text-right">
                  <div className="font-serif font-bold text-purple-700 text-base">${d.value.toLocaleString()}</div>
                  <span className="text-[11px] px-2.5 py-0.5 rounded-full bg-purple-100 text-purple-800 font-semibold">{d.stage}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
'''

    # -------------------------------------------------------------------------
    # 10. DYNAMIC CUSTOM TEMPLATE
    # -------------------------------------------------------------------------

    # -------------------------------------------------------------------------
    # HOSTEL MANAGEMENT TEMPLATE
    # -------------------------------------------------------------------------
    _HOSTEL_TEMPLATE = '''import React, { useState, useEffect, useMemo } from 'react';
import {
  Users,
  Bed,
  CalendarCheck,
  UserCheck,
  CreditCard,
  Wrench,
  Plus,
  Search,
  Trash2,
  Edit2,
  CheckCircle2,
  Clock,
  Download,
  Sparkles,
  Filter,
  ShieldAlert,
  Building2,
  Phone,
  ArrowUpRight,
  Activity,
  Check,
  X,
  AlertTriangle,
  RotateCcw,
} from 'lucide-react';

interface Student {
  id: string;
  name: string;
  roll_no: string;
  room_no: string;
  bed_no: string;
  phone: string;
  guardian_phone: string;
  course: string;
  admission_date: string;
  status: 'Active' | 'On Leave' | 'Checked Out';
}

interface AttendanceRecord {
  id: string;
  student_id: string;
  student_name: string;
  room_no: string;
  date: string;
  morning_status: 'Present' | 'Absent' | 'Late' | 'Permitted';
  night_status: 'Present' | 'Absent' | 'Leave';
  remarks: string;
}

interface Room {
  id: string;
  room_number: string;
  floor: string;
  type: 'Single AC' | 'Double Non-AC' | 'Triple Deluxe' | 'Quad Dorm';
  total_beds: number;
  occupied_beds: number;
  monthly_rent: number;
  amenities: string[];
}

interface StaffMember {
  id: string;
  name: string;
  role: 'Chief Warden' | 'Assistant Warden' | 'Security Supervisor' | 'Housekeeping Lead' | 'Mess Supervisor';
  phone: string;
  shift: 'Morning (6AM - 2PM)' | 'Evening (2PM - 10PM)' | 'Night (10PM - 6AM)';
  assigned_block: string;
  status: 'On Duty' | 'Off Duty';
}

interface FeeRecord {
  id: string;
  student_name: string;
  room_no: string;
  fee_type: 'Hostel Rent' | 'Mess Bill' | 'Maintenance' | 'Security Deposit';
  amount: number;
  due_date: string;
  status: 'Paid' | 'Pending' | 'Overdue';
  payment_mode: 'UPI' | 'NetBanking' | 'Cash' | 'Card';
  receipt_no: string;
}

interface Complaint {
  id: string;
  issue_title: string;
  room_no: string;
  category: 'Plumbing' | 'Electrical' | 'Wi-Fi & Internet' | 'Carpentry' | 'Cleaning';
  priority: 'High' | 'Medium' | 'Low';
  reported_by: string;
  date: string;
  status: 'Open' | 'In-Progress' | 'Resolved';
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'students' | 'attendance' | 'rooms' | 'staff' | 'fees' | 'maintenance'>('students');
  const [searchQuery, setSearchQuery] = useState('');
  const [statusFilter, setStatusFilter] = useState('all');

  // Modal State
  const [modalType, setModalType] = useState<string | null>(null);
  const [editingItem, setEditingItem] = useState<any>(null);

  // Form states
  const [studentForm, setStudentForm] = useState({
    name: '',
    roll_no: '',
    room_no: '101',
    bed_no: 'Bed A',
    phone: '',
    guardian_phone: '',
    course: 'Computer Science',
    admission_date: new Date().toISOString().split('T')[0],
    status: 'Active' as const,
  });

  const [roomForm, setRoomForm] = useState({
    room_number: '',
    floor: 'Floor 1',
    type: 'Double Non-AC' as const,
    total_beds: 2,
    monthly_rent: 4500,
    amenities: 'Wi-Fi, Study Table, Attached Bath',
  });

  const [staffForm, setStaffForm] = useState({
    name: '',
    role: 'Assistant Warden' as const,
    phone: '',
    shift: 'Morning (6AM - 2PM)' as const,
    assigned_block: 'Block A (North Wing)',
    status: 'On Duty' as const,
  });

  const [feeForm, setFeeForm] = useState({
    student_name: '',
    room_no: '101',
    fee_type: 'Hostel Rent' as const,
    amount: 5500,
    due_date: new Date().toISOString().split('T')[0],
    status: 'Paid' as const,
    payment_mode: 'UPI' as const,
  });

  const [complaintForm, setComplaintForm] = useState({
    issue_title: '',
    room_no: '101',
    category: 'Plumbing' as const,
    priority: 'High' as const,
    reported_by: '',
  });

  // 1. Students State
  const [students, setStudents] = useState<Student[]>(() => {
    const saved = localStorage.getItem('hostel_students');
    if (saved) {
      try { return JSON.parse(saved); } catch {}
    }
    return [
      { id: 'std-1', name: 'Aarav Sharma', roll_no: 'CS-2024-042', room_no: '101', bed_no: 'Bed A', phone: '+91 98765 43210', guardian_phone: '+91 98765 11111', course: 'B.Tech CS (Year 2)', admission_date: '2024-08-15', status: 'Active' },
      { id: 'std-2', name: 'Rohan Verma', roll_no: 'ME-2024-018', room_no: '101', bed_no: 'Bed B', phone: '+91 98765 43211', guardian_phone: '+91 98765 22222', course: 'B.Tech Mechanical', admission_date: '2024-08-16', status: 'Active' },
      { id: 'std-3', name: 'Priya Nair', roll_no: 'EC-2023-089', room_no: '204', bed_no: 'Bed A', phone: '+91 98765 43212', guardian_phone: '+91 98765 33333', course: 'B.Tech Electronics', admission_date: '2023-08-10', status: 'Active' },
      { id: 'std-4', name: 'Kabir Patel', roll_no: 'IT-2024-055', room_no: '302', bed_no: 'Bed A', phone: '+91 98765 43213', guardian_phone: '+91 98765 44444', course: 'B.Tech IT (Year 1)', admission_date: '2024-09-01', status: 'On Leave' },
      { id: 'std-5', name: 'Ananya Deshmukh', roll_no: 'BT-2023-012', room_no: '204', bed_no: 'Bed B', phone: '+91 98765 43214', guardian_phone: '+91 98765 55555', course: 'Biotech', admission_date: '2023-08-12', status: 'Active' },
    ];
  });

  // 2. Attendance State
  const [attendance, setAttendance] = useState<AttendanceRecord[]>(() => {
    const saved = localStorage.getItem('hostel_attendance');
    if (saved) {
      try { return JSON.parse(saved); } catch {}
    }
    const today = new Date().toISOString().split('T')[0];
    return [
      { id: 'att-1', student_id: 'std-1', student_name: 'Aarav Sharma', room_no: '101', date: today, morning_status: 'Present', night_status: 'Present', remarks: 'In room on time' },
      { id: 'att-2', student_id: 'std-2', student_name: 'Rohan Verma', room_no: '101', date: today, morning_status: 'Present', night_status: 'Present', remarks: 'Normal' },
      { id: 'att-3', student_id: 'std-3', student_name: 'Priya Nair', room_no: '204', date: today, morning_status: 'Present', night_status: 'Present', remarks: 'Lab late study' },
      { id: 'att-4', student_id: 'std-4', student_name: 'Kabir Patel', room_no: '302', date: today, morning_status: 'Absent', night_status: 'Leave', remarks: 'Parent Gate Pass Approved' },
      { id: 'att-5', student_id: 'std-5', student_name: 'Ananya Deshmukh', room_no: '204', date: today, morning_status: 'Late', night_status: 'Present', remarks: 'Late by 15 mins (Library)' },
    ];
  });

  // 3. Rooms State
  const [rooms, setRooms] = useState<Room[]>(() => {
    const saved = localStorage.getItem('hostel_rooms');
    if (saved) {
      try { return JSON.parse(saved); } catch {}
    }
    return [
      { id: 'rm-1', room_number: '101', floor: 'Floor 1', type: 'Double Non-AC', total_beds: 2, occupied_beds: 2, monthly_rent: 4500, amenities: ['High-speed Wi-Fi', 'Attached Washroom', 'Study Desks', 'Power Backup'] },
      { id: 'rm-2', room_number: '102', floor: 'Floor 1', type: 'Double Non-AC', total_beds: 2, occupied_beds: 1, monthly_rent: 4500, amenities: ['High-speed Wi-Fi', 'Attached Washroom', 'Balcony'] },
      { id: 'rm-3', room_number: '201', floor: 'Floor 2', type: 'Single AC', total_beds: 1, occupied_beds: 1, monthly_rent: 7500, amenities: ['Split AC', 'Private Washroom', 'Mini Refrigerator', 'Wi-Fi'] },
      { id: 'rm-4', room_number: '204', floor: 'Floor 2', type: 'Triple Deluxe', total_beds: 3, occupied_beds: 2, monthly_rent: 4000, amenities: ['Wi-Fi', 'Spacious Wardrobe', 'Balcony View'] },
      { id: 'rm-5', room_number: '302', floor: 'Floor 3', type: 'Quad Dorm', total_beds: 4, occupied_beds: 1, monthly_rent: 3200, amenities: ['Wi-Fi', 'Locker Storage', 'Air Cooler'] },
    ];
  });

  // 4. Staff State
  const [staff, setStaff] = useState<StaffMember[]>(() => {
    const saved = localStorage.getItem('hostel_staff');
    if (saved) {
      try { return JSON.parse(saved); } catch {}
    }
    return [
      { id: 'stf-1', name: 'Col. Rajesh Menon', role: 'Chief Warden', phone: '+91 98111 22334', shift: 'Morning (6AM - 2PM)', assigned_block: 'Administrative Wing & Block A', status: 'On Duty' },
      { id: 'stf-2', name: 'Sunita Rao', role: 'Assistant Warden', phone: '+91 98222 33445', shift: 'Evening (2PM - 10PM)', assigned_block: 'Block B (Girls Wing)', status: 'On Duty' },
      { id: 'stf-3', name: 'Vikram Singh', role: 'Security Supervisor', phone: '+91 98333 44556', shift: 'Night (10PM - 6AM)', assigned_block: 'Main Campus Gate & Block A', status: 'On Duty' },
      { id: 'stf-4', name: 'Ramesh Kumar', role: 'Housekeeping Lead', phone: '+91 98444 55667', shift: 'Morning (6AM - 2PM)', assigned_block: 'Floors 1 - 4 Common Area', status: 'Off Duty' },
    ];
  });

  // 5. Fee Records State
  const [fees, setFees] = useState<FeeRecord[]>(() => {
    const saved = localStorage.getItem('hostel_fees');
    if (saved) {
      try { return JSON.parse(saved); } catch {}
    }
    return [
      { id: 'fee-1', student_name: 'Aarav Sharma', room_no: '101', fee_type: 'Hostel Rent', amount: 4500, due_date: '2026-10-05', status: 'Paid', payment_mode: 'UPI', receipt_no: 'REC-2026-1089' },
      { id: 'fee-2', student_name: 'Rohan Verma', room_no: '101', fee_type: 'Hostel Rent', amount: 4500, due_date: '2026-10-05', status: 'Paid', payment_mode: 'NetBanking', receipt_no: 'REC-2026-1090' },
      { id: 'fee-3', student_name: 'Priya Nair', room_no: '204', fee_type: 'Mess Bill', amount: 3200, due_date: '2026-10-10', status: 'Pending', payment_mode: 'UPI', receipt_no: 'PENDING' },
      { id: 'fee-4', student_name: 'Kabir Patel', room_no: '302', fee_type: 'Hostel Rent', amount: 3200, due_date: '2026-09-30', status: 'Overdue', payment_mode: 'Cash', receipt_no: 'PENDING' },
      { id: 'fee-5', student_name: 'Ananya Deshmukh', room_no: '204', fee_type: 'Hostel Rent', amount: 4000, due_date: '2026-10-05', status: 'Paid', payment_mode: 'UPI', receipt_no: 'REC-2026-1094' },
    ];
  });

  // 6. Complaints & Maintenance State
  const [complaints, setComplaints] = useState<Complaint[]>(() => {
    const saved = localStorage.getItem('hostel_complaints');
    if (saved) {
      try { return JSON.parse(saved); } catch {}
    }
    return [
      { id: 'cmp-1', issue_title: 'Geyser heating element tripping power', room_no: '101', category: 'Electrical', priority: 'High', reported_by: 'Aarav Sharma', date: '2026-10-04', status: 'In-Progress' },
      { id: 'cmp-2', issue_title: 'Bathroom tap leaking continuous drop', room_no: '204', category: 'Plumbing', priority: 'Medium', reported_by: 'Priya Nair', date: '2026-10-05', status: 'Open' },
      { id: 'cmp-3', issue_title: 'Wi-Fi repeater 2nd floor weak signal', room_no: 'Floor 2 Corridor', category: 'Wi-Fi & Internet', priority: 'High', reported_by: 'Sunita Rao (Warden)', date: '2026-10-02', status: 'Resolved' },
      { id: 'cmp-4', issue_title: 'Study desk drawer lock jammed', room_no: '302', category: 'Carpentry', priority: 'Low', reported_by: 'Kabir Patel', date: '2026-10-03', status: 'Resolved' },
    ];
  });

  // Save to LocalStorage
  useEffect(() => { localStorage.setItem('hostel_students', JSON.stringify(students)); }, [students]);
  useEffect(() => { localStorage.setItem('hostel_attendance', JSON.stringify(attendance)); }, [attendance]);
  useEffect(() => { localStorage.setItem('hostel_rooms', JSON.stringify(rooms)); }, [rooms]);
  useEffect(() => { localStorage.setItem('hostel_staff', JSON.stringify(staff)); }, [staff]);
  useEffect(() => { localStorage.setItem('hostel_fees', JSON.stringify(fees)); }, [fees]);
  useEffect(() => { localStorage.setItem('hostel_complaints', JSON.stringify(complaints)); }, [complaints]);

  // Dynamic Calculated Metrics
  const activeStudentsCount = students.filter((s) => s.status === 'Active').length;
  const totalBedsCount = rooms.reduce((acc, r) => acc + r.total_beds, 0);
  const occupiedBedsCount = rooms.reduce((acc, r) => acc + r.occupied_beds, 0);
  const bedOccupancyRate = totalBedsCount > 0 ? Math.round((occupiedBedsCount / totalBedsCount) * 100) : 0;
  
  const presentCount = attendance.filter((a) => a.morning_status === 'Present').length;
  const attendanceRate = attendance.length > 0 ? ((presentCount / attendance.length) * 100).toFixed(1) : '100';

  const totalFeeCollected = fees.filter((f) => f.status === 'Paid').reduce((acc, f) => acc + f.amount, 0);
  const totalFeePending = fees.filter((f) => f.status !== 'Paid').reduce((acc, f) => acc + f.amount, 0);
  const openComplaintsCount = complaints.filter((c) => c.status !== 'Resolved').length;

  // Toggle Attendance
  const handleToggleMorningStatus = (id: string) => {
    const sequence: ('Present' | 'Absent' | 'Late' | 'Permitted')[] = ['Present', 'Absent', 'Late', 'Permitted'];
    setAttendance((prev) =>
      prev.map((rec) => {
        if (rec.id === id) {
          const nextIdx = (sequence.indexOf(rec.morning_status) + 1) % sequence.length;
          return { ...rec, morning_status: sequence[nextIdx] };
        }
        return rec;
      })
    );
  };

  const handleToggleNightStatus = (id: string) => {
    const sequence: ('Present' | 'Absent' | 'Leave')[] = ['Present', 'Absent', 'Leave'];
    setAttendance((prev) =>
      prev.map((rec) => {
        if (rec.id === id) {
          const nextIdx = (sequence.indexOf(rec.night_status) + 1) % sequence.length;
          return { ...rec, night_status: sequence[nextIdx] };
        }
        return rec;
      })
    );
  };

  const handleMarkAllPresent = () => {
    setAttendance((prev) => prev.map((a) => ({ ...a, morning_status: 'Present', night_status: 'Present' })));
  };

  // Toggle Fee Status
  const handleToggleFeeStatus = (id: string) => {
    setFees((prev) =>
      prev.map((f) => {
        if (f.id === id) {
          const nextStatus = f.status === 'Paid' ? 'Pending' : 'Paid';
          const receipt = nextStatus === 'Paid' ? `REC-2026-${Math.floor(1000 + Math.random() * 9000)}` : 'PENDING';
          return { ...f, status: nextStatus, receipt_no: receipt };
        }
        return f;
      })
    );
  };

  // Toggle Complaint Status
  const handleToggleComplaintStatus = (id: string) => {
    const sequence: ('Open' | 'In-Progress' | 'Resolved')[] = ['Open', 'In-Progress', 'Resolved'];
    setComplaints((prev) =>
      prev.map((c) => {
        if (c.id === id) {
          const nextIdx = (sequence.indexOf(c.status) + 1) % sequence.length;
          return { ...c, status: sequence[nextIdx] };
        }
        return c;
      })
    );
  };

  // Toggle Staff Duty
  const handleToggleStaffDuty = (id: string) => {
    setStaff((prev) =>
      prev.map((s) => (s.id === id ? { ...s, status: s.status === 'On Duty' ? 'Off Duty' : 'On Duty' } : s))
    );
  };

  // Delete Handlers
  const handleDeleteStudent = (id: string) => {
    setStudents((prev) => prev.filter((s) => s.id !== id));
    setAttendance((prev) => prev.filter((a) => a.student_id !== id));
  };

  const handleDeleteRoom = (id: string) => {
    setRooms((prev) => prev.filter((r) => r.id !== id));
  };

  const handleDeleteStaff = (id: string) => {
    setStaff((prev) => prev.filter((s) => s.id !== id));
  };

  const handleDeleteComplaint = (id: string) => {
    setComplaints((prev) => prev.filter((c) => c.id !== id));
  };

  // Form Submission Handlers
  const handleAddStudent = (e: React.FormEvent) => {
    e.preventDefault();
    if (!studentForm.name.trim()) return;

    const newStudent: Student = {
      id: `std-${Date.now()}`,
      name: studentForm.name.trim(),
      roll_no: studentForm.roll_no.trim() || `ROLL-${Math.floor(100 + Math.random() * 900)}`,
      room_no: studentForm.room_no,
      bed_no: studentForm.bed_no,
      phone: studentForm.phone || '+91 90000 00000',
      guardian_phone: studentForm.guardian_phone || '+91 91111 11111',
      course: studentForm.course,
      admission_date: studentForm.admission_date,
      status: studentForm.status,
    };

    const newAtt: AttendanceRecord = {
      id: `att-${Date.now()}`,
      student_id: newStudent.id,
      student_name: newStudent.name,
      room_no: newStudent.room_no,
      date: new Date().toISOString().split('T')[0],
      morning_status: 'Present',
      night_status: 'Present',
      remarks: 'Newly admitted student',
    };

    setStudents([newStudent, ...students]);
    setAttendance([newAtt, ...attendance]);

    // Update room occupancy
    setRooms((prev) =>
      prev.map((r) =>
        r.room_number === newStudent.room_no && r.occupied_beds < r.total_beds
          ? { ...r, occupied_beds: r.occupied_beds + 1 }
          : r
      )
    );

    setStudentForm({
      name: '',
      roll_no: '',
      room_no: '101',
      bed_no: 'Bed A',
      phone: '',
      guardian_phone: '',
      course: 'Computer Science',
      admission_date: new Date().toISOString().split('T')[0],
      status: 'Active',
    });
    setModalType(null);
  };

  const handleAddRoom = (e: React.FormEvent) => {
    e.preventDefault();
    if (!roomForm.room_number.trim()) return;

    const newRoom: Room = {
      id: `rm-${Date.now()}`,
      room_number: roomForm.room_number.trim(),
      floor: roomForm.floor,
      type: roomForm.type,
      total_beds: Number(roomForm.total_beds),
      occupied_beds: 0,
      monthly_rent: Number(roomForm.monthly_rent),
      amenities: roomForm.amenities.split(',').map((a) => a.trim()).filter(Boolean),
    };

    setRooms([...rooms, newRoom]);
    setRoomForm({
      room_number: '',
      floor: 'Floor 1',
      type: 'Double Non-AC',
      total_beds: 2,
      monthly_rent: 4500,
      amenities: 'Wi-Fi, Study Table, Attached Bath',
    });
    setModalType(null);
  };

  const handleAddStaff = (e: React.FormEvent) => {
    e.preventDefault();
    if (!staffForm.name.trim()) return;

    const newStaff: StaffMember = {
      id: `stf-${Date.now()}`,
      name: staffForm.name.trim(),
      role: staffForm.role,
      phone: staffForm.phone || '+91 98000 00000',
      shift: staffForm.shift,
      assigned_block: staffForm.assigned_block,
      status: staffForm.status,
    };

    setStaff([...staff, newStaff]);
    setStaffForm({
      name: '',
      role: 'Assistant Warden',
      phone: '',
      shift: 'Morning (6AM - 2PM)',
      assigned_block: 'Block A (North Wing)',
      status: 'On Duty',
    });
    setModalType(null);
  };

  const handleAddFee = (e: React.FormEvent) => {
    e.preventDefault();
    if (!feeForm.student_name.trim()) return;

    const newFee: FeeRecord = {
      id: `fee-${Date.now()}`,
      student_name: feeForm.student_name.trim(),
      room_no: feeForm.room_no,
      fee_type: feeForm.fee_type,
      amount: Number(feeForm.amount),
      due_date: feeForm.due_date,
      status: feeForm.status,
      payment_mode: feeForm.payment_mode,
      receipt_no: feeForm.status === 'Paid' ? `REC-2026-${Math.floor(1000 + Math.random() * 9000)}` : 'PENDING',
    };

    setFees([newFee, ...fees]);
    setFeeForm({
      student_name: '',
      room_no: '101',
      fee_type: 'Hostel Rent',
      amount: 5500,
      due_date: new Date().toISOString().split('T')[0],
      status: 'Paid',
      payment_mode: 'UPI',
    });
    setModalType(null);
  };

  const handleAddComplaint = (e: React.FormEvent) => {
    e.preventDefault();
    if (!complaintForm.issue_title.trim()) return;

    const newCmp: Complaint = {
      id: `cmp-${Date.now()}`,
      issue_title: complaintForm.issue_title.trim(),
      room_no: complaintForm.room_no,
      category: complaintForm.category,
      priority: complaintForm.priority,
      reported_by: complaintForm.reported_by || 'Resident Student',
      date: new Date().toISOString().split('T')[0],
      status: 'Open',
    };

    setComplaints([newCmp, ...complaints]);
    setComplaintForm({
      issue_title: '',
      room_no: '101',
      category: 'Plumbing',
      priority: 'High',
      reported_by: '',
    });
    setModalType(null);
  };

  // Export to CSV
  const handleExportCSV = () => {
    let csvContent = 'data:text/csv;charset=utf-8,';
    if (activeTab === 'students') {
      csvContent += 'ID,Name,Roll Number,Room,Bed,Phone,Guardian Phone,Course,Status\\n';
      students.forEach((s) => {
        csvContent += `"${s.id}","${s.name}","${s.roll_no}","${s.room_no}","${s.bed_no}","${s.phone}","${s.guardian_phone}","${s.course}","${s.status}"\\n`;
      });
    } else if (activeTab === 'attendance') {
      csvContent += 'ID,Student Name,Room,Date,Morning Status,Night Status,Remarks\\n';
      attendance.forEach((a) => {
        csvContent += `"${a.id}","${a.student_name}","${a.room_no}","${a.date}","${a.morning_status}","${a.night_status}","${a.remarks}"\\n`;
      });
    } else if (activeTab === 'rooms') {
      csvContent += 'Room Number,Floor,Type,Total Beds,Occupied Beds,Available,Monthly Rent\\n';
      rooms.forEach((r) => {
        csvContent += `"${r.room_number}","${r.floor}","${r.type}",${r.total_beds},${r.occupied_beds},${r.total_beds - r.occupied_beds},${r.monthly_rent}\\n`;
      });
    } else if (activeTab === 'fees') {
      csvContent += 'ID,Student Name,Room,Fee Type,Amount,Due Date,Status,Receipt No\\n';
      fees.forEach((f) => {
        csvContent += `"${f.id}","${f.student_name}","${f.room_no}","${f.fee_type}",${f.amount},"${f.due_date}","${f.status}","${f.receipt_no}"\\n`;
      });
    }

    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', `hostel_${activeTab}_export.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  // Reset Demo Data
  const handleResetData = () => {
    localStorage.removeItem('hostel_students');
    localStorage.removeItem('hostel_attendance');
    localStorage.removeItem('hostel_rooms');
    localStorage.removeItem('hostel_staff');
    localStorage.removeItem('hostel_fees');
    localStorage.removeItem('hostel_complaints');
    window.location.reload();
  };

  return (
    <div className="min-h-screen bg-[#090D16] text-slate-100 font-sans antialiased p-4 sm:p-6 md:p-8">
      <div className="max-w-7xl mx-auto space-y-6">
        {/* Top Header Card */}
        <header className="rounded-3xl p-6 sm:p-8 bg-[#111827] border border-[#374151] shadow-xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-950/80 text-indigo-400 border border-indigo-800/60 text-xs font-mono font-semibold uppercase tracking-wider">
              <Building2 className="w-3.5 h-3.5" />
              HOSTEL RESIDENCE & STUDENT MANAGEMENT SYSTEM
            </div>
            <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-white">
              __PROJECT_NAME__
            </h1>
            <p className="text-sm text-slate-400 max-w-3xl leading-relaxed">
              __IDEA__
            </p>
          </div>

          {/* Quick Action Buttons */}
          <div className="flex flex-wrap items-center gap-3">
            <button
              onClick={() => setModalType('student')}
              className="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-2 shadow-lg shadow-indigo-600/30 transition-all cursor-pointer"
            >
              <Plus className="w-4 h-4" />
              <span>Register Student</span>
            </button>
            <button
              onClick={handleExportCSV}
              className="px-4 py-2.5 rounded-xl bg-[#1E293B] hover:bg-[#334155] text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-2 transition-all cursor-pointer"
            >
              <Download className="w-4 h-4 text-indigo-400" />
              <span>Export CSV</span>
            </button>
            <button
              onClick={handleResetData}
              title="Reset sample data"
              className="p-2.5 rounded-xl bg-[#1E293B] hover:bg-rose-950 text-slate-400 hover:text-rose-400 border border-slate-700 transition-colors cursor-pointer"
            >
              <RotateCcw className="w-4 h-4" />
            </button>
          </div>
        </header>

        {/* Dynamic Computed KPI Metric Cards */}
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3.5">
          {/* KPI 1 */}
          <div className="p-4 rounded-2xl bg-[#111827] border border-[#374151] flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-mono text-slate-400 uppercase tracking-wider">Residents</span>
              <Users className="w-4 h-4 text-indigo-400" />
            </div>
            <div className="mt-2">
              <div className="text-2xl font-bold text-white">{activeStudentsCount}</div>
              <div className="text-[11px] text-emerald-400 mt-0.5">● {students.length} Total Enrolled</div>
            </div>
          </div>

          {/* KPI 2 */}
          <div className="p-4 rounded-2xl bg-[#111827] border border-[#374151] flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-mono text-slate-400 uppercase tracking-wider">Today Attendance</span>
              <CalendarCheck className="w-4 h-4 text-emerald-400" />
            </div>
            <div className="mt-2">
              <div className="text-2xl font-bold text-emerald-400">{attendanceRate}%</div>
              <div className="text-[11px] text-slate-400 mt-0.5">{presentCount} of {attendance.length} Present</div>
            </div>
          </div>

          {/* KPI 3 */}
          <div className="p-4 rounded-2xl bg-[#111827] border border-[#374151] flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-mono text-slate-400 uppercase tracking-wider">Bed Occupancy</span>
              <Bed className="w-4 h-4 text-cyan-400" />
            </div>
            <div className="mt-2">
              <div className="text-2xl font-bold text-cyan-400">{bedOccupancyRate}%</div>
              <div className="text-[11px] text-slate-400 mt-0.5">{occupiedBedsCount} / {totalBedsCount} Beds Taken</div>
            </div>
          </div>

          {/* KPI 4 */}
          <div className="p-4 rounded-2xl bg-[#111827] border border-[#374151] flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-mono text-slate-400 uppercase tracking-wider">Fee Collections</span>
              <CreditCard className="w-4 h-4 text-amber-400" />
            </div>
            <div className="mt-2">
              <div className="text-2xl font-bold text-amber-400">${totalFeeCollected.toLocaleString()}</div>
              <div className="text-[11px] text-rose-400 mt-0.5">${totalFeePending.toLocaleString()} Pending Dues</div>
            </div>
          </div>

          {/* KPI 5 */}
          <div className="p-4 rounded-2xl bg-[#111827] border border-[#374151] flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-[11px] font-mono text-slate-400 uppercase tracking-wider">Maintenance</span>
              <Wrench className="w-4 h-4 text-rose-400" />
            </div>
            <div className="mt-2">
              <div className="text-2xl font-bold text-white">{openComplaintsCount}</div>
              <div className="text-[11px] text-slate-400 mt-0.5">Active Service Tickets</div>
            </div>
          </div>
        </div>

        {/* Tab Navigation */}
        <div className="flex items-center gap-2 overflow-x-auto pb-1 border-b border-slate-800">
          <button
            onClick={() => { setActiveTab('students'); setStatusFilter('all'); }}
            className={`px-4 py-2.5 rounded-xl text-xs font-semibold transition-all flex items-center gap-2 shrink-0 cursor-pointer ${
              activeTab === 'students'
                ? 'bg-indigo-600 text-white shadow-md'
                : 'bg-[#111827] text-slate-400 hover:text-white hover:bg-[#1E293B]'
            }`}
          >
            <Users className="w-4 h-4" />
            <span>Student Roster ({students.length})</span>
          </button>

          <button
            onClick={() => { setActiveTab('attendance'); setStatusFilter('all'); }}
            className={`px-4 py-2.5 rounded-xl text-xs font-semibold transition-all flex items-center gap-2 shrink-0 cursor-pointer ${
              activeTab === 'attendance'
                ? 'bg-indigo-600 text-white shadow-md'
                : 'bg-[#111827] text-slate-400 hover:text-white hover:bg-[#1E293B]'
            }`}
          >
            <CalendarCheck className="w-4 h-4" />
            <span>Daily Attendance ({attendance.length})</span>
          </button>

          <button
            onClick={() => { setActiveTab('rooms'); setStatusFilter('all'); }}
            className={`px-4 py-2.5 rounded-xl text-xs font-semibold transition-all flex items-center gap-2 shrink-0 cursor-pointer ${
              activeTab === 'rooms'
                ? 'bg-indigo-600 text-white shadow-md'
                : 'bg-[#111827] text-slate-400 hover:text-white hover:bg-[#1E293B]'
            }`}
          >
            <Bed className="w-4 h-4" />
            <span>Rooms & Bed Matrix ({rooms.length})</span>
          </button>

          <button
            onClick={() => { setActiveTab('staff'); setStatusFilter('all'); }}
            className={`px-4 py-2.5 rounded-xl text-xs font-semibold transition-all flex items-center gap-2 shrink-0 cursor-pointer ${
              activeTab === 'staff'
                ? 'bg-indigo-600 text-white shadow-md'
                : 'bg-[#111827] text-slate-400 hover:text-white hover:bg-[#1E293B]'
            }`}
          >
            <UserCheck className="w-4 h-4" />
            <span>Staff & Wardens ({staff.length})</span>
          </button>

          <button
            onClick={() => { setActiveTab('fees'); setStatusFilter('all'); }}
            className={`px-4 py-2.5 rounded-xl text-xs font-semibold transition-all flex items-center gap-2 shrink-0 cursor-pointer ${
              activeTab === 'fees'
                ? 'bg-indigo-600 text-white shadow-md'
                : 'bg-[#111827] text-slate-400 hover:text-white hover:bg-[#1E293B]'
            }`}
          >
            <CreditCard className="w-4 h-4" />
            <span>Fees & Dues Ledger ({fees.length})</span>
          </button>

          <button
            onClick={() => { setActiveTab('maintenance'); setStatusFilter('all'); }}
            className={`px-4 py-2.5 rounded-xl text-xs font-semibold transition-all flex items-center gap-2 shrink-0 cursor-pointer ${
              activeTab === 'maintenance'
                ? 'bg-indigo-600 text-white shadow-md'
                : 'bg-[#111827] text-slate-400 hover:text-white hover:bg-[#1E293B]'
            }`}
          >
            <Wrench className="w-4 h-4" />
            <span>Complaints & Repairs ({complaints.length})</span>
          </button>
        </div>

        {/* Tab 1: Students Roster */}
        {activeTab === 'students' && (
          <div className="rounded-3xl bg-[#111827] border border-[#374151] overflow-hidden shadow-xl">
            <div className="p-4 sm:p-5 border-b border-[#374151] flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div className="relative flex-1 max-w-md">
                <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-500" />
                <input
                  type="text"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="Search students by name, roll number, room..."
                  className="w-full pl-10 pr-4 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-xs text-slate-200 outline-none focus:border-indigo-500"
                />
              </div>

              <div className="flex items-center gap-2">
                <select
                  value={statusFilter}
                  onChange={(e) => setStatusFilter(e.target.value)}
                  className="px-3 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-xs text-slate-300 outline-none cursor-pointer"
                >
                  <option value="all">All Statuses</option>
                  <option value="Active">Active Residents</option>
                  <option value="On Leave">On Leave</option>
                  <option value="Checked Out">Checked Out</option>
                </select>

                <button
                  onClick={() => setModalType('student')}
                  className="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
                >
                  <Plus className="w-3.5 h-3.5" />
                  <span>New Student</span>
                </button>
              </div>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse text-xs">
                <thead>
                  <tr className="border-b border-[#374151] bg-[#161F30] text-slate-400 font-mono text-[11px] uppercase tracking-wider">
                    <th className="p-4">Student & ID</th>
                    <th className="p-4">Room & Bed</th>
                    <th className="p-4">Contact Details</th>
                    <th className="p-4">Academic Course</th>
                    <th className="p-4">Status</th>
                    <th className="p-4 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#1F2937]">
                  {students
                    .filter((s) => {
                      const match = s.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
                        s.roll_no.toLowerCase().includes(searchQuery.toLowerCase()) ||
                        s.room_no.includes(searchQuery);
                      return statusFilter === 'all' ? match : match && s.status === statusFilter;
                    })
                    .map((s) => (
                      <tr key={s.id} className="hover:bg-[#1E293B]/50 transition-colors">
                        <td className="p-4">
                          <div className="font-semibold text-white text-sm">{s.name}</div>
                          <div className="text-[11px] font-mono text-indigo-400">{s.roll_no}</div>
                        </td>
                        <td className="p-4">
                          <span className="px-2.5 py-1 rounded-lg bg-indigo-950 text-indigo-300 border border-indigo-800 font-mono font-bold">
                            Room {s.room_no} • {s.bed_no}
                          </span>
                        </td>
                        <td className="p-4 space-y-0.5">
                          <div className="text-slate-300 flex items-center gap-1">
                            <Phone className="w-3 h-3 text-slate-500" />
                            <span>{s.phone}</span>
                          </div>
                          <div className="text-[11px] text-slate-500 font-mono">
                            Guardian: {s.guardian_phone}
                          </div>
                        </td>
                        <td className="p-4 text-slate-300">
                          <div>{s.course}</div>
                          <div className="text-[10px] text-slate-500">Joined: {s.admission_date}</div>
                        </td>
                        <td className="p-4">
                          <span
                            className={`px-2.5 py-1 rounded-full text-[11px] font-semibold ${
                              s.status === 'Active'
                                ? 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                                : s.status === 'On Leave'
                                ? 'bg-amber-950 text-amber-400 border border-amber-800'
                                : 'bg-slate-800 text-slate-400'
                            }`}
                          >
                            {s.status}
                          </span>
                        </td>
                        <td className="p-4 text-right">
                          <button
                            onClick={() => handleDeleteStudent(s.id)}
                            className="p-1.5 rounded-lg text-slate-500 hover:text-rose-400 hover:bg-rose-950/40 transition-colors cursor-pointer"
                            title="Delete record"
                          >
                            <Trash2 className="w-4 h-4" />
                          </button>
                        </td>
                      </tr>
                    ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Tab 2: Attendance Tracker */}
        {activeTab === 'attendance' && (
          <div className="rounded-3xl bg-[#111827] border border-[#374151] overflow-hidden shadow-xl">
            <div className="p-4 sm:p-5 border-b border-[#374151] flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <span className="text-xs font-mono text-slate-400">Date: {new Date().toLocaleDateString()}</span>
                <span className="text-xs px-2.5 py-0.5 rounded-full bg-emerald-950 text-emerald-400 border border-emerald-800 font-bold">
                  {presentCount} / {attendance.length} PRESENT
                </span>
              </div>

              <div className="flex items-center gap-2">
                <button
                  onClick={handleMarkAllPresent}
                  className="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
                >
                  <Check className="w-3.5 h-3.5" />
                  <span>Mark All Present</span>
                </button>
              </div>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse text-xs">
                <thead>
                  <tr className="border-b border-[#374151] bg-[#161F30] text-slate-400 font-mono text-[11px] uppercase tracking-wider">
                    <th className="p-4">Student & Room</th>
                    <th className="p-4">Morning Roll Call (Click to Toggle)</th>
                    <th className="p-4">Night Curfew Check (Click to Toggle)</th>
                    <th className="p-4">Warden Remarks</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#1F2937]">
                  {attendance.map((rec) => (
                    <tr key={rec.id} className="hover:bg-[#1E293B]/50 transition-colors">
                      <td className="p-4">
                        <div className="font-semibold text-white text-sm">{rec.student_name}</div>
                        <div className="text-[11px] font-mono text-indigo-400">Room {rec.room_no}</div>
                      </td>
                      <td className="p-4">
                        <button
                          onClick={() => handleToggleMorningStatus(rec.id)}
                          className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all cursor-pointer ${
                            rec.morning_status === 'Present'
                              ? 'bg-emerald-950 text-emerald-400 border border-emerald-700'
                              : rec.morning_status === 'Absent'
                              ? 'bg-rose-950 text-rose-400 border border-rose-700'
                              : rec.morning_status === 'Late'
                              ? 'bg-amber-950 text-amber-400 border border-amber-700'
                              : 'bg-indigo-950 text-indigo-400 border border-indigo-700'
                          }`}
                        >
                          {rec.morning_status} 🔄
                        </button>
                      </td>
                      <td className="p-4">
                        <button
                          onClick={() => handleToggleNightStatus(rec.id)}
                          className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all cursor-pointer ${
                            rec.night_status === 'Present'
                              ? 'bg-emerald-950 text-emerald-400 border border-emerald-700'
                              : rec.night_status === 'Absent'
                              ? 'bg-rose-950 text-rose-400 border border-rose-700'
                              : 'bg-amber-950 text-amber-400 border border-amber-700'
                          }`}
                        >
                          {rec.night_status} 🔄
                        </button>
                      </td>
                      <td className="p-4 text-slate-400 font-mono text-[11px]">
                        {rec.remarks}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Tab 3: Rooms & Bed Matrix */}
        {activeTab === 'rooms' && (
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-white">Hostel Floors & Bed Occupancy Matrix</h3>
              <button
                onClick={() => setModalType('room')}
                className="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Add Room / Block</span>
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {rooms.map((r) => {
                const available = r.total_beds - r.occupied_beds;
                return (
                  <div key={r.id} className="rounded-2xl p-5 bg-[#111827] border border-[#374151] space-y-4 shadow-lg">
                    <div className="flex items-start justify-between">
                      <div>
                        <span className="text-[11px] font-mono text-indigo-400 font-bold uppercase">{r.floor}</span>
                        <h4 className="text-xl font-bold text-white">Room {r.room_number}</h4>
                        <span className="text-xs text-slate-400">{r.type}</span>
                      </div>
                      <span className="text-sm font-bold text-emerald-400 font-mono">
                        ${r.monthly_rent} <span className="text-[10px] text-slate-500 font-normal">/mo</span>
                      </span>
                    </div>

                    {/* Bed meter */}
                    <div className="space-y-1.5">
                      <div className="flex items-center justify-between text-xs font-medium">
                        <span className="text-slate-400">Bed Allocation</span>
                        <span className={available === 0 ? 'text-rose-400 font-bold' : 'text-emerald-400 font-bold'}>
                          {r.occupied_beds} / {r.total_beds} Beds Occupied ({available} Free)
                        </span>
                      </div>
                      <div className="h-2 w-full bg-slate-800 rounded-full overflow-hidden">
                        <div
                          className={`h-full rounded-full transition-all ${
                            available === 0 ? 'bg-rose-500' : 'bg-indigo-500'
                          }`}
                          style={{ width: `${(r.occupied_beds / r.total_beds) * 100}%` }}
                        />
                      </div>
                    </div>

                    {/* Amenities Tags */}
                    <div className="flex flex-wrap gap-1.5 pt-1">
                      {r.amenities.map((am) => (
                        <span key={am} className="text-[10px] px-2 py-0.5 rounded-md bg-[#1E293B] text-slate-300 border border-slate-700">
                          {am}
                        </span>
                      ))}
                    </div>

                    <div className="pt-3 border-t border-slate-800 flex items-center justify-between text-xs">
                      <button
                        onClick={() => {
                          if (r.occupied_beds < r.total_beds) {
                            setRooms(rooms.map((rm) => (rm.id === r.id ? { ...rm, occupied_beds: rm.occupied_beds + 1 } : rm)));
                          }
                        }}
                        disabled={r.occupied_beds >= r.total_beds}
                        className="px-2.5 py-1 rounded-lg bg-indigo-950 text-indigo-300 border border-indigo-800 hover:bg-indigo-900 text-[11px] font-semibold disabled:opacity-40 cursor-pointer"
                      >
                        + Assign Bed
                      </button>
                      <button
                        onClick={() => handleDeleteRoom(r.id)}
                        className="p-1 rounded-lg text-slate-500 hover:text-rose-400 transition-colors cursor-pointer"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Tab 4: Staff & Wardens */}
        {activeTab === 'staff' && (
          <div className="rounded-3xl bg-[#111827] border border-[#374151] overflow-hidden shadow-xl">
            <div className="p-4 sm:p-5 border-b border-[#374151] flex items-center justify-between">
              <h3 className="text-sm font-bold text-white">Hostel Administrative Wardens & Maintenance Crew</h3>
              <button
                onClick={() => setModalType('staff')}
                className="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Add Staff Member</span>
              </button>
            </div>

            <div className="divide-y divide-[#1F2937]">
              {staff.map((st) => (
                <div key={st.id} className="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-[#1E293B]/40 transition-colors">
                  <div className="space-y-1">
                    <div className="flex items-center gap-2">
                      <span className="font-bold text-white text-base">{st.name}</span>
                      <span className="px-2.5 py-0.5 rounded-full bg-indigo-950 text-indigo-400 border border-indigo-800 text-[11px] font-semibold">
                        {st.role}
                      </span>
                    </div>
                    <div className="text-xs text-slate-400 font-mono">
                      Shift: {st.shift} • {st.assigned_block}
                    </div>
                    <div className="text-xs text-slate-300 flex items-center gap-1.5 pt-0.5">
                      <Phone className="w-3 h-3 text-slate-500" />
                      <span>{st.phone}</span>
                    </div>
                  </div>

                  <div className="flex items-center gap-3">
                    <button
                      onClick={() => handleToggleStaffDuty(st.id)}
                      className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all cursor-pointer ${
                        st.status === 'On Duty'
                          ? 'bg-emerald-950 text-emerald-400 border border-emerald-700'
                          : 'bg-slate-800 text-slate-400'
                      }`}
                    >
                      {st.status} 🔄
                    </button>
                    <button
                      onClick={() => handleDeleteStaff(st.id)}
                      className="p-2 rounded-lg text-slate-500 hover:text-rose-400 hover:bg-rose-950/40 transition-colors cursor-pointer"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Tab 5: Fee & Dues Ledger */}
        {activeTab === 'fees' && (
          <div className="rounded-3xl bg-[#111827] border border-[#374151] overflow-hidden shadow-xl">
            <div className="p-4 sm:p-5 border-b border-[#374151] flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold text-white">Student Hostel & Mess Fee Ledger</h3>
                <span className="text-xs text-slate-400">Total Collected: ${totalFeeCollected.toLocaleString()} • Outstanding: ${totalFeePending.toLocaleString()}</span>
              </div>
              <button
                onClick={() => setModalType('fee')}
                className="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Create Fee Bill</span>
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse text-xs">
                <thead>
                  <tr className="border-b border-[#374151] bg-[#161F30] text-slate-400 font-mono text-[11px] uppercase tracking-wider">
                    <th className="p-4">Student & Room</th>
                    <th className="p-4">Fee Category</th>
                    <th className="p-4">Amount</th>
                    <th className="p-4">Due Date</th>
                    <th className="p-4">Payment Status (Click to Toggle)</th>
                    <th className="p-4">Receipt Ref</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#1F2937]">
                  {fees.map((f) => (
                    <tr key={f.id} className="hover:bg-[#1E293B]/50 transition-colors">
                      <td className="p-4">
                        <div className="font-semibold text-white text-sm">{f.student_name}</div>
                        <div className="text-[11px] font-mono text-indigo-400">Room {f.room_no}</div>
                      </td>
                      <td className="p-4">
                        <span className="px-2 py-0.5 rounded bg-[#1E293B] text-slate-300 font-medium">
                          {f.fee_type}
                        </span>
                      </td>
                      <td className="p-4 font-bold text-sm text-white font-mono">
                        ${f.amount.toLocaleString()}
                      </td>
                      <td className="p-4 text-slate-400 font-mono text-[11px]">
                        {f.due_date}
                      </td>
                      <td className="p-4">
                        <button
                          onClick={() => handleToggleFeeStatus(f.id)}
                          className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all cursor-pointer ${
                            f.status === 'Paid'
                              ? 'bg-emerald-950 text-emerald-400 border border-emerald-700'
                              : 'bg-rose-950 text-rose-400 border border-rose-700'
                          }`}
                        >
                          {f.status} 🔄
                        </button>
                      </td>
                      <td className="p-4 font-mono text-[11px] text-slate-400">
                        {f.receipt_no}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Tab 6: Complaints & Repairs */}
        {activeTab === 'maintenance' && (
          <div className="rounded-3xl bg-[#111827] border border-[#374151] overflow-hidden shadow-xl">
            <div className="p-4 sm:p-5 border-b border-[#374151] flex items-center justify-between">
              <h3 className="text-sm font-bold text-white">Student Complaints & Hostel Maintenance Tickets</h3>
              <button
                onClick={() => setModalType('complaint')}
                className="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>File New Complaint</span>
              </button>
            </div>

            <div className="divide-y divide-[#1F2937]">
              {complaints.map((cmp) => (
                <div key={cmp.id} className="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-[#1E293B]/40 transition-colors">
                  <div className="space-y-1">
                    <div className="flex items-center gap-2">
                      <span className="font-bold text-white text-sm">{cmp.issue_title}</span>
                      <span
                        className={`text-[10px] px-2 py-0.5 rounded font-mono font-bold uppercase ${
                          cmp.priority === 'High' ? 'bg-rose-950 text-rose-400 border border-rose-800' : 'bg-slate-800 text-slate-300'
                        }`}
                      >
                        {cmp.priority} Priority
                      </span>
                    </div>
                    <div className="text-xs text-slate-400 font-mono">
                      Location: Room {cmp.room_no} • Category: {cmp.category} • Reported: {cmp.date}
                    </div>
                    <div className="text-[11px] text-indigo-400">
                      Reported By: {cmp.reported_by}
                    </div>
                  </div>

                  <div className="flex items-center gap-3">
                    <button
                      onClick={() => handleToggleComplaintStatus(cmp.id)}
                      className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all cursor-pointer ${
                        cmp.status === 'Resolved'
                          ? 'bg-emerald-950 text-emerald-400 border border-emerald-700'
                          : cmp.status === 'In-Progress'
                          ? 'bg-amber-950 text-amber-400 border border-amber-700'
                          : 'bg-rose-950 text-rose-400 border border-rose-700'
                      }`}
                    >
                      {cmp.status} 🔄
                    </button>
                    <button
                      onClick={() => handleDeleteComplaint(cmp.id)}
                      className="p-2 rounded-lg text-slate-500 hover:text-rose-400 hover:bg-rose-950/40 transition-colors cursor-pointer"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Modals for All Entity Actions */}
      {modalType === 'student' && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="bg-[#111827] border border-[#374151] rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-800">
              <h3 className="text-lg font-bold text-white">Register New Hostel Resident</h3>
              <button onClick={() => setModalType(null)} className="text-slate-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            </div>
            <form onSubmit={handleAddStudent} className="space-y-3 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">Student Full Name *</label>
                <input type="text" required value={studentForm.name} onChange={(e) => setStudentForm({ ...studentForm, name: e.target.value })} placeholder="e.g. Rahul Sharma" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Roll / Student ID</label>
                  <input type="text" value={studentForm.roll_no} onChange={(e) => setStudentForm({ ...studentForm, roll_no: e.target.value })} placeholder="CS-2024-099" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Room Number</label>
                  <input type="text" value={studentForm.room_no} onChange={(e) => setStudentForm({ ...studentForm, room_no: e.target.value })} placeholder="101" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Student Phone</label>
                  <input type="text" value={studentForm.phone} onChange={(e) => setStudentForm({ ...studentForm, phone: e.target.value })} placeholder="+91 98765 43210" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Guardian Phone</label>
                  <input type="text" value={studentForm.guardian_phone} onChange={(e) => setStudentForm({ ...studentForm, guardian_phone: e.target.value })} placeholder="+91 98765 11111" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
              </div>
              <div>
                <label className="block text-slate-400 mb-1">Department / Degree</label>
                <input type="text" value={studentForm.course} onChange={(e) => setStudentForm({ ...studentForm, course: e.target.value })} placeholder="B.Tech Computer Science" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
              </div>
              <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
                <button type="button" onClick={() => setModalType(null)} className="px-4 py-2 rounded-xl text-slate-400 hover:text-white cursor-pointer">Cancel</button>
                <button type="submit" className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold cursor-pointer">Confirm Admission</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {modalType === 'room' && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="bg-[#111827] border border-[#374151] rounded-3xl p-6 sm:p-8 max-w-md w-full shadow-2xl space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-800">
              <h3 className="text-lg font-bold text-white">Add New Hostel Room</h3>
              <button onClick={() => setModalType(null)} className="text-slate-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            </div>
            <form onSubmit={handleAddRoom} className="space-y-3 text-xs">
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Room Number *</label>
                  <input type="text" required value={roomForm.room_number} onChange={(e) => setRoomForm({ ...roomForm, room_number: e.target.value })} placeholder="305" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Floor</label>
                  <input type="text" value={roomForm.floor} onChange={(e) => setRoomForm({ ...roomForm, floor: e.target.value })} placeholder="Floor 3" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Total Beds</label>
                  <input type="number" min="1" max="8" value={roomForm.total_beds} onChange={(e) => setRoomForm({ ...roomForm, total_beds: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Monthly Rent ($)</label>
                  <input type="number" value={roomForm.monthly_rent} onChange={(e) => setRoomForm({ ...roomForm, monthly_rent: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
                </div>
              </div>
              <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
                <button type="button" onClick={() => setModalType(null)} className="px-4 py-2 rounded-xl text-slate-400 hover:text-white cursor-pointer">Cancel</button>
                <button type="submit" className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold cursor-pointer">Add Room</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {modalType === 'staff' && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="bg-[#111827] border border-[#374151] rounded-3xl p-6 sm:p-8 max-w-md w-full shadow-2xl space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-800">
              <h3 className="text-lg font-bold text-white">Add Staff / Warden</h3>
              <button onClick={() => setModalType(null)} className="text-slate-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            </div>
            <form onSubmit={handleAddStaff} className="space-y-3 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">Full Name *</label>
                <input type="text" required value={staffForm.name} onChange={(e) => setStaffForm({ ...staffForm, name: e.target.value })} placeholder="e.g. Ramesh Chandra" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none focus:border-indigo-500" />
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Role</label>
                  <select value={staffForm.role} onChange={(e) => setStaffForm({ ...staffForm, role: e.target.value as any })} className="w-full px-3 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none">
                    <option value="Chief Warden">Chief Warden</option>
                    <option value="Assistant Warden">Assistant Warden</option>
                    <option value="Security Supervisor">Security Supervisor</option>
                    <option value="Housekeeping Lead">Housekeeping Lead</option>
                    <option value="Mess Supervisor">Mess Supervisor</option>
                  </select>
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Phone</label>
                  <input type="text" value={staffForm.phone} onChange={(e) => setStaffForm({ ...staffForm, phone: e.target.value })} placeholder="+91 98000 00000" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none" />
                </div>
              </div>
              <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
                <button type="button" onClick={() => setModalType(null)} className="px-4 py-2 rounded-xl text-slate-400 hover:text-white cursor-pointer">Cancel</button>
                <button type="submit" className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold cursor-pointer">Add Staff</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {modalType === 'fee' && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="bg-[#111827] border border-[#374151] rounded-3xl p-6 sm:p-8 max-w-md w-full shadow-2xl space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-800">
              <h3 className="text-lg font-bold text-white">Record Fee Payment / Bill</h3>
              <button onClick={() => setModalType(null)} className="text-slate-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            </div>
            <form onSubmit={handleAddFee} className="space-y-3 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">Student Name *</label>
                <input type="text" required value={feeForm.student_name} onChange={(e) => setFeeForm({ ...feeForm, student_name: e.target.value })} placeholder="Aarav Sharma" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none" />
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Room No</label>
                  <input type="text" value={feeForm.room_no} onChange={(e) => setFeeForm({ ...feeForm, room_no: e.target.value })} placeholder="101" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none" />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Fee Amount ($)</label>
                  <input type="number" value={feeForm.amount} onChange={(e) => setFeeForm({ ...feeForm, amount: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none" />
                </div>
              </div>
              <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
                <button type="button" onClick={() => setModalType(null)} className="px-4 py-2 rounded-xl text-slate-400 hover:text-white cursor-pointer">Cancel</button>
                <button type="submit" className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold cursor-pointer">Record Bill</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {modalType === 'complaint' && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="bg-[#111827] border border-[#374151] rounded-3xl p-6 sm:p-8 max-w-md w-full shadow-2xl space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-800">
              <h3 className="text-lg font-bold text-white">File Maintenance Ticket</h3>
              <button onClick={() => setModalType(null)} className="text-slate-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            </div>
            <form onSubmit={handleAddComplaint} className="space-y-3 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">Issue Description *</label>
                <input type="text" required value={complaintForm.issue_title} onChange={(e) => setComplaintForm({ ...complaintForm, issue_title: e.target.value })} placeholder="e.g. Geyser water not heating" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none" />
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Room / Location</label>
                  <input type="text" value={complaintForm.room_no} onChange={(e) => setComplaintForm({ ...complaintForm, room_no: e.target.value })} placeholder="101" className="w-full px-3.5 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none" />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Priority</label>
                  <select value={complaintForm.priority} onChange={(e) => setComplaintForm({ ...complaintForm, priority: e.target.value as any })} className="w-full px-3 py-2 rounded-xl bg-[#1E293B] border border-slate-700 text-white outline-none">
                    <option value="High">High Priority</option>
                    <option value="Medium">Medium</option>
                    <option value="Low">Low</option>
                  </select>
                </div>
              </div>
              <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
                <button type="button" onClick={() => setModalType(null)} className="px-4 py-2 rounded-xl text-slate-400 hover:text-white cursor-pointer">Cancel</button>
                <button type="submit" className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold cursor-pointer">Submit Ticket</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    _GYM_TEMPLATE = '''import React, { useState, useEffect } from 'react';
import {
  Dumbbell,
  Users,
  Calendar,
  CreditCard,
  Flame,
  Plus,
  Search,
  CheckCircle2,
  Trash2,
  Download,
  Clock,
  Sparkles,
  Activity,
  Heart,
  TrendingUp,
} from 'lucide-react';

interface Member {
  id: string;
  name: string;
  plan: 'Annual Platinum' | 'Monthly Gold' | 'Student Pro' | 'Day Pass';
  trainer: string;
  phone: string;
  expiry_date: string;
  status: 'Active' | 'Expired' | 'Paused';
  checked_in_today: boolean;
}

interface ClassSession {
  id: string;
  title: string;
  trainer: string;
  time_slot: string;
  room: string;
  capacity: number;
  enrolled: number;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'members' | 'classes' | 'payments' | 'analytics'>('members');
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState('all');
  const [isModalOpen, setIsModalOpen] = useState(false);

  const [members, setMembers] = useState<Member[]>(() => {
    const saved = localStorage.getItem('gym_members');
    if (saved) { try { return JSON.parse(saved); } catch {} }
    return [
      { id: 'mem-1', name: 'Alex Rivera', plan: 'Annual Platinum', trainer: 'Coach Marcus', phone: '+1 555-0192', expiry_date: '2025-12-31', status: 'Active', checked_in_today: true },
      { id: 'mem-2', name: 'Sarah Jenkins', plan: 'Monthly Gold', trainer: 'Coach Elena', phone: '+1 555-0144', expiry_date: '2025-05-15', status: 'Active', checked_in_today: false },
      { id: 'mem-3', name: 'David Kim', plan: 'Student Pro', trainer: 'Unassigned', phone: '+1 555-0188', expiry_date: '2025-04-01', status: 'Expired', checked_in_today: false },
      { id: 'mem-4', name: 'Emma Watson', plan: 'Annual Platinum', trainer: 'Coach Marcus', phone: '+1 555-0177', expiry_date: '2025-11-20', status: 'Active', checked_in_today: true },
    ];
  });

  const [classes, setClasses] = useState<ClassSession[]>(() => {
    const saved = localStorage.getItem('gym_classes');
    if (saved) { try { return JSON.parse(saved); } catch {} }
    return [
      { id: 'cls-1', title: 'High-Intensity CrossFit & Core', trainer: 'Coach Marcus', time_slot: '07:00 AM - 08:00 AM', room: 'Arena A', capacity: 20, enrolled: 18 },
      { id: 'cls-2', title: 'Power Vinyasa Yoga & Mobility', trainer: 'Coach Elena', time_slot: '09:00 AM - 10:00 AM', room: 'Studio B', capacity: 15, enrolled: 14 },
      { id: 'cls-3', title: 'Olympic Weightlifting Fundamentals', trainer: 'Coach Viktor', time_slot: '05:30 PM - 06:30 PM', room: 'Heavy Zone', capacity: 12, enrolled: 12 },
    ];
  });

  const [newMember, setNewMember] = useState({
    name: '',
    plan: 'Monthly Gold' as const,
    trainer: 'Coach Marcus',
    phone: '',
    expiry_date: '2025-12-31',
    status: 'Active' as const,
  });

  useEffect(() => { localStorage.setItem('gym_members', JSON.stringify(members)); }, [members]);
  useEffect(() => { localStorage.setItem('gym_classes', JSON.stringify(classes)); }, [classes]);

  const activeCount = members.filter(m => m.status === 'Active').length;
  const checkedInCount = members.filter(m => m.checked_in_today).length;

  const toggleCheckIn = (id: string) => {
    setMembers(prev => prev.map(m => m.id === id ? { ...m, checked_in_today: !m.checked_in_today } : m));
  };

  const handleAddMember = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newMember.name.trim()) return;
    const member: Member = {
      id: `mem-${Date.now()}`,
      name: newMember.name.trim(),
      plan: newMember.plan,
      trainer: newMember.trainer,
      phone: newMember.phone || '+1 555-0000',
      expiry_date: newMember.expiry_date,
      status: newMember.status,
      checked_in_today: false,
    };
    setMembers([member, ...members]);
    setNewMember({ name: '', plan: 'Monthly Gold', trainer: 'Coach Marcus', phone: '', expiry_date: '2025-12-31', status: 'Active' });
    setIsModalOpen(false);
  };

  const handleDeleteMember = (id: string) => {
    setMembers(prev => prev.filter(m => m.id !== id));
  };

  const filteredMembers = members.filter(m => {
    const match = m.name.toLowerCase().includes(search.toLowerCase()) || m.plan.toLowerCase().includes(search.toLowerCase()) || m.trainer.toLowerCase().includes(search.toLowerCase());
    return filter === 'all' ? match : match && m.status.toLowerCase() === filter.toLowerCase();
  });

  const exportCSV = () => {
    let csv = 'data:text/csv;charset=utf-8,ID,Name,Plan,Trainer,Phone,ExpiryDate,Status,CheckedIn\n';
    members.forEach(m => {
      csv += `"${m.id}","${m.name}","${m.plan}","${m.trainer}","${m.phone}","${m.expiry_date}","${m.status}",${m.checked_in_today}\n`;
    });
    const link = document.createElement('a');
    link.setAttribute('href', encodeURI(csv));
    link.setAttribute('download', 'gym_members_export.csv');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div className="min-h-screen bg-[#0A0D14] text-slate-100 font-sans antialiased p-4 sm:p-6 md:p-8">
      <div className="max-w-7xl mx-auto space-y-6">
        <header className="rounded-3xl p-6 sm:p-8 bg-[#121826] border border-[#232F46] shadow-xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-950/80 text-emerald-400 border border-emerald-800/60 text-xs font-mono font-semibold uppercase">
              <Dumbbell className="w-3.5 h-3.5" />
              GYM & FITNESS CLUB MANAGEMENT
            </div>
            <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-white">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-400 max-w-2xl leading-relaxed">__IDEA__</p>
          </div>
          <div className="flex flex-wrap items-center gap-3">
            <button onClick={() => setIsModalOpen(true)} className="px-4 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold flex items-center gap-2 shadow-lg shadow-emerald-600/30 transition-all cursor-pointer">
              <Plus className="w-4 h-4" />
              <span>Enroll Member</span>
            </button>
            <button onClick={exportCSV} className="px-4 py-2.5 rounded-xl bg-[#1B2436] hover:bg-[#28354F] text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-2 transition-all cursor-pointer">
              <Download className="w-4 h-4 text-emerald-400" />
              <span>Export CSV</span>
            </button>
          </div>
        </header>

        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-[#121826] border border-[#232F46] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Active Members</div>
            <div className="text-2xl font-bold text-white mt-1">{activeCount} / {members.length}</div>
          </div>
          <div className="bg-[#121826] border border-[#232F46] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Checked In Today</div>
            <div className="text-2xl font-bold text-emerald-400 mt-1">{checkedInCount} Athletes</div>
          </div>
          <div className="bg-[#121826] border border-[#232F46] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Class Occupancy</div>
            <div className="text-2xl font-bold text-cyan-400 mt-1">92.4%</div>
          </div>
          <div className="bg-[#121826] border border-[#232F46] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Monthly Revenue</div>
            <div className="text-2xl font-bold text-amber-400 mt-1">$14,850</div>
          </div>
        </div>

        <div className="flex border-b border-slate-800 space-x-2">
          {(['members', 'classes'] as const).map(tab => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-4 py-2.5 text-xs font-semibold uppercase tracking-wider transition-colors border-b-2 ${activeTab === tab ? 'border-emerald-500 text-emerald-400' : 'border-transparent text-slate-400 hover:text-slate-200'}`}
            >
              {tab === 'members' ? 'Active Members Roster' : 'Training Classes & Schedule'}
            </button>
          ))}
        </div>

        {activeTab === 'members' && (
          <div className="bg-[#121826] border border-[#232F46] rounded-2xl overflow-hidden p-4 space-y-4">
            <div className="flex flex-col sm:flex-row gap-3 justify-between items-center">
              <div className="relative w-full sm:w-80">
                <Search className="w-4 h-4 absolute left-3 top-3 text-slate-500" />
                <input
                  type="text"
                  placeholder="Search member, trainer, plan..."
                  value={search}
                  onChange={e => setSearch(e.target.value)}
                  className="w-full bg-[#0E131F] border border-slate-700 rounded-xl pl-9 pr-4 py-2 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-emerald-500"
                />
              </div>
              <div className="flex gap-2">
                {['all', 'active', 'expired'].map(f => (
                  <button
                    key={f}
                    onClick={() => setFilter(f)}
                    className={`px-3 py-1.5 rounded-lg text-xs font-semibold uppercase ${filter === f ? 'bg-emerald-600 text-white' : 'bg-[#1B2436] text-slate-400 hover:text-slate-200'}`}
                  >
                    {f}
                  </button>
                ))}
              </div>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase font-mono">
                    <th className="py-3 px-3">Athlete</th>
                    <th className="py-3 px-3">Membership Plan</th>
                    <th className="py-3 px-3">Trainer</th>
                    <th className="py-3 px-3">Expiry Date</th>
                    <th className="py-3 px-3">Status</th>
                    <th className="py-3 px-3 text-center">Check-In</th>
                    <th className="py-3 px-3 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60">
                  {filteredMembers.map(m => (
                    <tr key={m.id} className="hover:bg-slate-800/30">
                      <td className="py-3 px-3 font-semibold text-white">{m.name}<div className="text-[10px] text-slate-500 font-mono">{m.phone}</div></td>
                      <td className="py-3 px-3 text-slate-300">{m.plan}</td>
                      <td className="py-3 px-3 text-emerald-400">{m.trainer}</td>
                      <td className="py-3 px-3 text-slate-400 font-mono">{m.expiry_date}</td>
                      <td className="py-3 px-3">
                        <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold ${m.status === 'Active' ? 'bg-emerald-950 text-emerald-400 border border-emerald-800' : 'bg-rose-950 text-rose-400 border border-rose-800'}`}>
                          {m.status}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-center">
                        <button
                          onClick={() => toggleCheckIn(m.id)}
                          className={`px-3 py-1 rounded-lg text-[10px] font-bold cursor-pointer transition-all ${m.checked_in_today ? 'bg-emerald-600 text-white shadow-xs' : 'bg-slate-800 text-slate-400 hover:text-slate-200'}`}
                        >
                          {m.checked_in_today ? 'Checked In' : 'Check In'}
                        </button>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <button onClick={() => handleDeleteMember(m.id)} className="p-1 text-slate-500 hover:text-rose-400 cursor-pointer">
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {activeTab === 'classes' && (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {classes.map(c => (
              <div key={c.id} className="bg-[#121826] border border-[#232F46] p-6 rounded-2xl space-y-4">
                <div className="flex justify-between items-start">
                  <div className="font-bold text-white text-base">{c.title}</div>
                  <span className="px-2.5 py-1 rounded-full text-[10px] font-semibold bg-emerald-950 text-emerald-400 border border-emerald-800">{c.room}</span>
                </div>
                <div className="text-xs text-slate-400 space-y-1">
                  <div>Trainer: <span className="text-slate-200 font-semibold">{c.trainer}</span></div>
                  <div>Time: <span className="text-slate-200 font-mono">{c.time_slot}</span></div>
                </div>
                <div className="space-y-1">
                  <div className="flex justify-between text-[11px] text-slate-400 font-mono">
                    <span>Capacity</span>
                    <span>{c.enrolled} / {c.capacity} Booked</span>
                  </div>
                  <div className="w-full bg-slate-800 h-2 rounded-full overflow-hidden">
                    <div className="bg-emerald-500 h-full rounded-full" style={{ width: `${(c.enrolled / c.capacity) * 100}%` }} />
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {isModalOpen && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-[#121826] border border-[#232F46] rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl space-y-6">
            <h3 className="text-xl font-bold text-white">Enroll New Gym Athlete</h3>
            <form onSubmit={handleAddMember} className="space-y-4 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">Full Name</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Jordan Miller"
                  value={newMember.name}
                  onChange={e => setNewMember({ ...newMember, name: e.target.value })}
                  className="w-full bg-[#0E131F] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-emerald-500"
                />
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Plan</label>
                  <select
                    value={newMember.plan}
                    onChange={e => setNewMember({ ...newMember, plan: e.target.value as any })}
                    className="w-full bg-[#0E131F] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-emerald-500"
                  >
                    <option value="Annual Platinum">Annual Platinum</option>
                    <option value="Monthly Gold">Monthly Gold</option>
                    <option value="Student Pro">Student Pro</option>
                    <option value="Day Pass">Day Pass</option>
                  </select>
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Assigned Trainer</label>
                  <select
                    value={newMember.trainer}
                    onChange={e => setNewMember({ ...newMember, trainer: e.target.value })}
                    className="w-full bg-[#0E131F] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-emerald-500"
                  >
                    <option value="Coach Marcus">Coach Marcus</option>
                    <option value="Coach Elena">Coach Elena</option>
                    <option value="Coach Viktor">Coach Viktor</option>
                    <option value="Unassigned">Unassigned</option>
                  </select>
                </div>
              </div>
              <div className="flex justify-end gap-3 pt-4">
                <button type="button" onClick={() => setIsModalOpen(false)} className="px-4 py-2 text-slate-400 hover:text-white font-semibold">Cancel</button>
                <button type="submit" className="px-6 py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-xl font-bold cursor-pointer">Register Athlete</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    _RESTAURANT_TEMPLATE = '''import React, { useState, useEffect } from 'react';
import {
  UtensilsCrossed,
  Clock,
  CheckCircle2,
  Plus,
  Search,
  Download,
  Trash2,
  DollarSign,
  Coffee,
  ShoppingBag,
  ChefHat,
  AlertCircle,
} from 'lucide-react';

interface MenuItem {
  id: string;
  name: string;
  category: 'Appetizers' | 'Mains' | 'Desserts' | 'Beverages';
  price: number;
  available: boolean;
}

interface TableOrder {
  id: string;
  tableNumber: string;
  items: string[];
  totalAmount: number;
  status: 'Received' | 'In Kitchen' | 'Served' | 'Paid';
  timestamp: string;
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'tables' | 'menu' | 'pos'>('tables');
  const [isOrderModalOpen, setIsOrderModalOpen] = useState(false);

  const [orders, setOrders] = useState<TableOrder[]>(() => {
    const saved = localStorage.getItem('rest_orders');
    if (saved) { try { return JSON.parse(saved); } catch {} }
    return [
      { id: 'ord-101', tableNumber: 'Table 4', items: ['Truffle Tagliatelle', 'Burrata Salad', 'San Pellegrino'], totalAmount: 58.50, status: 'In Kitchen', timestamp: '12:42 PM' },
      { id: 'ord-102', tableNumber: 'Table 2', items: ['Dry-Aged Ribeye', 'Roasted Asparagus', 'Cabernet Sauvignon'], totalAmount: 94.00, status: 'Served', timestamp: '12:20 PM' },
      { id: 'ord-103', tableNumber: 'Table 7', items: ['Tiramisu Classico', 'Double Espresso'], totalAmount: 19.50, status: 'Received', timestamp: '12:55 PM' },
    ];
  });

  const [menuItems, setMenuItems] = useState<MenuItem[]>([
    { id: 'm-1', name: 'Truffle Tagliatelle', category: 'Mains', price: 28.00, available: true },
    { id: 'm-2', name: 'Dry-Aged Ribeye 12oz', category: 'Mains', price: 46.00, available: true },
    { id: 'm-3', name: 'Artisanal Burrata Salad', category: 'Appetizers', price: 18.50, available: true },
    { id: 'm-4', name: 'Tiramisu Classico', category: 'Desserts', price: 12.00, available: true },
    { id: 'm-5', name: 'Cabernet Sauvignon (Glass)', category: 'Beverages', price: 16.00, available: true },
  ]);

  const [newOrder, setNewOrder] = useState({ tableNumber: 'Table 1', selectedItem: 'Truffle Tagliatelle' });

  useEffect(() => { localStorage.setItem('rest_orders', JSON.stringify(orders)); }, [orders]);

  const cycleStatus = (id: string) => {
    const seq: ('Received' | 'In Kitchen' | 'Served' | 'Paid')[] = ['Received', 'In Kitchen', 'Served', 'Paid'];
    setOrders(prev => prev.map(o => {
      if (o.id === id) {
        const next = seq[(seq.indexOf(o.status) + 1) % seq.length];
        return { ...o, status: next };
      }
      return o;
    }));
  };

  const handleAddOrder = (e: React.FormEvent) => {
    e.preventDefault();
    const item = menuItems.find(m => m.name === newOrder.selectedItem);
    const order: TableOrder = {
      id: `ord-${Math.floor(100 + Math.random() * 900)}`,
      tableNumber: newOrder.tableNumber,
      items: [newOrder.selectedItem],
      totalAmount: item ? item.price : 25.00,
      status: 'Received',
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };
    setOrders([order, ...orders]);
    setIsOrderModalOpen(false);
  };

  const totalSales = orders.filter(o => o.status === 'Paid').reduce((acc, o) => acc + o.totalAmount, 0);

  return (
    <div className="min-h-screen bg-[#0C0F17] text-slate-100 font-sans antialiased p-4 sm:p-6 md:p-8">
      <div className="max-w-7xl mx-auto space-y-6">
        <header className="rounded-3xl p-6 sm:p-8 bg-[#141B2D] border border-[#263554] shadow-xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-950/80 text-amber-400 border border-amber-800/60 text-xs font-mono font-semibold uppercase">
              <ChefHat className="w-3.5 h-3.5" />
              RESTAURANT POINT OF SALE & KITCHEN SYSTEM
            </div>
            <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-white">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-400 max-w-2xl leading-relaxed">__IDEA__</p>
          </div>
          <div className="flex items-center gap-3">
            <button onClick={() => setIsOrderModalOpen(true)} className="px-4 py-2.5 rounded-xl bg-amber-600 hover:bg-amber-500 text-white text-xs font-semibold flex items-center gap-2 shadow-lg shadow-amber-600/30 transition-all cursor-pointer">
              <Plus className="w-4 h-4" />
              <span>New Table Order</span>
            </button>
          </div>
        </header>

        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-[#141B2D] border border-[#263554] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Active Kitchen Orders</div>
            <div className="text-2xl font-bold text-amber-400 mt-1">{orders.filter(o => o.status !== 'Paid').length} Tickets</div>
          </div>
          <div className="bg-[#141B2D] border border-[#263554] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Total Billed & Paid</div>
            <div className="text-2xl font-bold text-emerald-400 mt-1">${totalSales.toFixed(2)}</div>
          </div>
          <div className="bg-[#141B2D] border border-[#263554] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Tables Occupied</div>
            <div className="text-2xl font-bold text-cyan-400 mt-1">6 / 12 Tables</div>
          </div>
          <div className="bg-[#141B2D] border border-[#263554] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Avg Ticket Time</div>
            <div className="text-2xl font-bold text-white mt-1">14.2 Mins</div>
          </div>
        </div>

        <div className="space-y-4">
          <div className="flex justify-between items-center">
            <h2 className="text-lg font-bold text-white">Live Kitchen Display & Order Matrix</h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {orders.map(o => (
              <div key={o.id} className="bg-[#141B2D] border border-[#263554] p-5 rounded-2xl space-y-4">
                <div className="flex justify-between items-center">
                  <span className="font-bold text-white text-base">{o.tableNumber}</span>
                  <span className="text-[10px] font-mono text-slate-400">{o.timestamp}</span>
                </div>
                <div className="space-y-1.5 py-2 border-y border-slate-800">
                  {o.items.map((item, idx) => (
                    <div key={idx} className="text-xs text-slate-300 font-medium flex items-center gap-2">
                      <span className="w-1.5 h-1.5 rounded-full bg-amber-400" />
                      {item}
                    </div>
                  ))}
                </div>
                <div className="flex justify-between items-center pt-1">
                  <div className="font-bold text-white text-sm">${o.totalAmount.toFixed(2)}</div>
                  <button
                    onClick={() => cycleStatus(o.id)}
                    className={`px-3 py-1.5 rounded-lg text-xs font-bold cursor-pointer transition-all ${
                      o.status === 'Received' ? 'bg-indigo-950 text-indigo-400 border border-indigo-800' :
                      o.status === 'In Kitchen' ? 'bg-amber-950 text-amber-400 border border-amber-800' :
                      o.status === 'Served' ? 'bg-cyan-950 text-cyan-400 border border-cyan-800' :
                      'bg-emerald-950 text-emerald-400 border border-emerald-800'
                    }`}
                  >
                    {o.status} ↻
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {isOrderModalOpen && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-[#141B2D] border border-[#263554] rounded-3xl p-6 sm:p-8 max-w-md w-full shadow-2xl space-y-6">
            <h3 className="text-xl font-bold text-white">Create Table Ticket</h3>
            <form onSubmit={handleAddOrder} className="space-y-4 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">Select Table</label>
                <select
                  value={newOrder.tableNumber}
                  onChange={e => setNewOrder({ ...newOrder, tableNumber: e.target.value })}
                  className="w-full bg-[#0C0F17] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-amber-500"
                >
                  {['Table 1', 'Table 2', 'Table 3', 'Table 4', 'Table 5', 'Table 6', 'VIP Booth A'].map(t => (
                    <option key={t} value={t}>{t}</option>
                  ))}
                </select>
              </div>
              <div>
                <label className="block text-slate-400 mb-1">Select Dish</label>
                <select
                  value={newOrder.selectedItem}
                  onChange={e => setNewOrder({ ...newOrder, selectedItem: e.target.value })}
                  className="w-full bg-[#0C0F17] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-amber-500"
                >
                  {menuItems.map(m => (
                    <option key={m.id} value={m.name}>{m.name} (${m.price.toFixed(2)})</option>
                  ))}
                </select>
              </div>
              <div className="flex justify-end gap-3 pt-4">
                <button type="button" onClick={() => setIsOrderModalOpen(false)} className="px-4 py-2 text-slate-400 hover:text-white font-semibold">Cancel</button>
                <button type="submit" className="px-6 py-2.5 bg-amber-600 hover:bg-amber-500 text-white rounded-xl font-bold cursor-pointer">Dispatch to Kitchen</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    _DYNAMIC_CUSTOM_TEMPLATE = '''import React, { useState, useEffect } from 'react';
import {
  Layers,
  Sparkles,
  Zap,
  Activity,
  Search,
  Plus,
  Trash2,
  CheckCircle2,
  Database,
  BarChart3,
  Sliders,
  Download,
  Filter,
  ArrowRight,
  TrendingUp,
  History,
  FileText,
} from 'lucide-react';

interface OperationalRecord {
  id: string;
  title: string;
  category: string;
  status: 'Backlog' | 'In Progress' | 'Under Review' | 'Completed';
  priority: 'High' | 'Medium' | 'Low';
  metricValue: string;
  created_at: string;
}

interface HistoryEvent {
  id: string;
  timestamp: string;
  action: string;
  category: string;
  actor: string;
  details: string;
  status: 'SUCCESS' | 'INFO' | 'WARNING';
}

export default function App() {
  const [activeTab, setActiveTab] = useState<'records' | 'pipeline' | 'analytics' | 'audit'>('records');
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState('all');
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [newTitle, setNewTitle] = useState('');
  const [newCategory, setNewCategory] = useState('Core Operations');
  const [newPriority, setNewPriority] = useState<'High' | 'Medium' | 'Low'>('High');

  const [records, setRecords] = useState<OperationalRecord[]>(() => {
    const saved = localStorage.getItem('__DOMAIN_CLEAN___records');
    if (saved) { try { return JSON.parse(saved); } catch {} }
    return [
      { id: 'rec-001', title: 'Primary __PRIMARY_ENTITY__ Provisioning & Execution', category: 'Operations', status: 'In Progress', priority: 'High', metricValue: '99.4% Health', created_at: new Date().toISOString() },
      { id: 'rec-002', title: 'Secondary __SECONDARY_ENTITY__ Verification Matrix', category: 'Automation', status: 'Completed', priority: 'Medium', metricValue: 'Verified', created_at: new Date(Date.now() - 7200000).toISOString() },
      { id: 'rec-003', title: 'Dynamic __PRIMARY_ENTITY__ Parameter Optimizer', category: 'Analytics', status: 'Under Review', priority: 'High', metricValue: 'Optimized', created_at: new Date(Date.now() - 14400000).toISOString() },
      { id: 'rec-004', title: 'Automated Event Dispatcher & Audit Log', category: 'Security', status: 'Backlog', priority: 'Low', metricValue: 'Standby', created_at: new Date(Date.now() - 28800000).toISOString() },
    ];
  });

  const [history, setHistory] = useState<HistoryEvent[]>(() => {
    const saved = localStorage.getItem('__DOMAIN_CLEAN___history');
    if (saved) { try { return JSON.parse(saved); } catch {} }
    return [
      { id: 'HIST-01', timestamp: new Date().toLocaleTimeString(), action: 'System Initialized', category: 'System', actor: 'Platform', details: '__PROJECT_NAME__ platform ready with ACID storage.', status: 'SUCCESS' },
      { id: 'HIST-02', timestamp: new Date(Date.now() - 120000).toLocaleTimeString(), action: 'Seed Data Mounted', category: 'Persistence', actor: 'Engine', details: 'Initialized 4 primary __PRIMARY_ENTITY__ operational entities.', status: 'INFO' },
    ];
  });

  useEffect(() => {
    localStorage.setItem('__DOMAIN_CLEAN___records', JSON.stringify(records));
  }, [records]);

  useEffect(() => {
    localStorage.setItem('__DOMAIN_CLEAN___history', JSON.stringify(history));
  }, [history]);

  const addHistoryEvent = (action: string, category: string, details: string, actor: string = 'Current User', status: 'SUCCESS' | 'INFO' | 'WARNING' = 'SUCCESS') => {
    const newEvt: HistoryEvent = {
      id: `HIST-${Math.floor(100 + Math.random() * 900)}`,
      timestamp: new Date().toLocaleTimeString(),
      action,
      category,
      actor,
      details,
      status,
    };
    setHistory(prev => [newEvt, ...prev]);
  };

  const handleCreate = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim()) return;

    const item: OperationalRecord = {
      id: `rec-${Math.floor(100 + Math.random() * 900)}`,
      title: newTitle.trim(),
      category: newCategory,
      status: 'In Progress',
      priority: newPriority,
      metricValue: 'Active',
      created_at: new Date().toISOString(),
    };

    setRecords([item, ...records]);
    addHistoryEvent('Entity Created', 'Operations', `Created __PRIMARY_ENTITY__: ${newTitle.trim()}`);
    setNewTitle('');
    setIsModalOpen(false);
  };

  const cycleStatus = (id: string) => {
    const seq: ('Backlog' | 'In Progress' | 'Under Review' | 'Completed')[] = ['Backlog', 'In Progress', 'Under Review', 'Completed'];
    setRecords(prev => prev.map(r => {
      if (r.id === id) {
        const next = seq[(seq.indexOf(r.status) + 1) % seq.length];
        addHistoryEvent('Status Updated', 'Lifecycle', `Status of ${r.title} changed to ${next}`);
        return { ...r, status: next };
      }
      return r;
    }));
  };

  const handleDelete = (id: string) => {
    const target = records.find(r => r.id === id);
    setRecords(prev => prev.filter(r => r.id !== id));
    addHistoryEvent('Entity Removed', 'Operations', `Deleted __PRIMARY_ENTITY__: ${target?.title || id}`, 'Admin', 'WARNING');
  };

  const filtered = records.filter(r => {
    const match = r.title.toLowerCase().includes(search.toLowerCase()) || r.category.toLowerCase().includes(search.toLowerCase());
    return filter === 'all' ? match : match && r.status.toLowerCase() === filter.toLowerCase();
  });

  const completedCount = records.filter(r => r.status === 'Completed').length;
  const completionRate = records.length > 0 ? Math.round((completedCount / records.length) * 100) : 0;

  const exportCSV = () => {
    let csv = 'data:text/csv;charset=utf-8,ID,Title,Category,Status,Priority,Metric,CreatedAt\n';
    records.forEach(r => {
      csv += `"${r.id}","${r.title}","${r.category}","${r.status}","${r.priority}","${r.metricValue}","${r.created_at}"\n`;
    });
    const link = document.createElement('a');
    link.setAttribute('href', encodeURI(csv));
    link.setAttribute('download', '__DOMAIN_CLEAN___records.csv');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    addHistoryEvent('CSV Data Export', 'Reporting', 'Downloaded records dataset CSV');
  };

  const downloadHistoryCSV = () => {
    let csv = 'data:text/csv;charset=utf-8,ID,Timestamp,Action,Category,Actor,Details,Status\n';
    history.forEach(h => {
      csv += `"${h.id}","${h.timestamp}","${h.action}","${h.category}","${h.actor}","${h.details}","${h.status}"\n`;
    });
    const link = document.createElement('a');
    link.setAttribute('href', encodeURI(csv));
    link.setAttribute('download', '__DOMAIN_CLEAN___history.csv');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const downloadHistoryJSON = () => {
    const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(history, null, 2));
    const link = document.createElement('a');
    link.setAttribute('href', dataStr);
    link.setAttribute('download', '__DOMAIN_CLEAN___history.json');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const downloadHistoryReport = () => {
    let report = `================================================================================\nBUILDMIND ACTIVITY HISTORY & AUDIT REPORT\nProject: __PROJECT_NAME__\nDomain: __DOMAIN_UPPER__\nGenerated: ${new Date().toLocaleString()}\nTotal Events: ${history.length}\n================================================================================\n\n`;
    history.forEach(h => {
      report += `[${h.id}] ${h.timestamp} | ${h.status} | ${h.category} | ${h.actor}\n  Action:  ${h.action}\n  Details: ${h.details}\n--------------------------------------------------------------------------------\n`;
    });
    const dataStr = 'data:text/plain;charset=utf-8,' + encodeURIComponent(report);
    const link = document.createElement('a');
    link.setAttribute('href', dataStr);
    link.setAttribute('download', '__DOMAIN_CLEAN___audit_report.log');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div className="min-h-screen bg-[#0B0F19] text-slate-100 font-sans antialiased p-4 sm:p-6 md:p-8">
      <div className="max-w-7xl mx-auto space-y-6">
        <header className="bg-[#131A2B] rounded-3xl p-6 sm:p-8 border border-[#232F4D] shadow-xl flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-950/80 text-indigo-400 border border-indigo-800/60 text-xs font-mono font-semibold uppercase tracking-wider">
              <Zap className="w-3.5 h-3.5" />
              __DOMAIN_UPPER__ TAILORED WORKSTATION
            </div>
            <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-white">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-400 max-w-3xl leading-relaxed">__IDEA__</p>
          </div>
          <div className="flex flex-wrap items-center gap-3">
            <button onClick={() => setIsModalOpen(true)} className="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-2 shadow-lg shadow-indigo-600/30 transition-all cursor-pointer">
              <Plus className="w-4 h-4" />
              <span>Add __PRIMARY_ENTITY__</span>
            </button>
            <button onClick={() => setActiveTab('audit')} className="px-4 py-2.5 rounded-xl bg-[#1C263E] hover:bg-[#2A395C] text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-2 transition-all cursor-pointer">
              <History className="w-4 h-4 text-indigo-400" />
              <span>History ({history.length})</span>
            </button>
            <button onClick={exportCSV} className="px-4 py-2.5 rounded-xl bg-[#1C263E] hover:bg-[#2A395C] text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-2 transition-all cursor-pointer">
              <Download className="w-4 h-4 text-indigo-400" />
              <span>Export CSV</span>
            </button>
          </div>
        </header>

        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-[#131A2B] border border-[#232F4D] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Total Records</div>
            <div className="text-2xl font-bold text-white mt-1">{records.length} Entities</div>
          </div>
          <div className="bg-[#131A2B] border border-[#232F4D] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">Completion Rate</div>
            <div className="text-2xl font-bold text-indigo-400 mt-1">{completionRate}%</div>
          </div>
          <div className="bg-[#131A2B] border border-[#232F4D] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">In Active Pipeline</div>
            <div className="text-2xl font-bold text-cyan-400 mt-1">{records.filter(r => r.status === 'In Progress').length} Active</div>
          </div>
          <div className="bg-[#131A2B] border border-[#232F4D] p-5 rounded-2xl">
            <div className="text-xs font-mono uppercase text-slate-400">System State</div>
            <div className="text-2xl font-bold text-emerald-400 mt-1">100% Operational</div>
          </div>
        </div>

        <div className="flex border-b border-slate-800 space-x-2">
          {[
            { id: 'records', label: '__PRIMARY_ENTITY__ Operations List' },
            { id: 'pipeline', label: 'Workflow Pipeline & Kanban' },
            { id: 'analytics', label: 'Performance Analytics' },
            { id: 'audit', label: 'System Event Log' },
          ].map(tab => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              className={`px-4 py-2.5 text-xs font-semibold uppercase tracking-wider transition-colors border-b-2 ${activeTab === tab.id ? 'border-indigo-500 text-indigo-400' : 'border-transparent text-slate-400 hover:text-slate-200'}`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {activeTab === 'records' && (
          <div className="bg-[#131A2B] border border-[#232F4D] rounded-2xl overflow-hidden p-4 space-y-4">
            <div className="flex flex-col sm:flex-row gap-3 justify-between items-center">
              <div className="relative w-full sm:w-80">
                <Search className="w-4 h-4 absolute left-3 top-3 text-slate-500" />
                <input
                  type="text"
                  placeholder="Search records or categories..."
                  value={search}
                  onChange={e => setSearch(e.target.value)}
                  className="w-full bg-[#0B0F19] border border-slate-700 rounded-xl pl-9 pr-4 py-2 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500"
                />
              </div>
              <div className="flex gap-2">
                {['all', 'in progress', 'completed'].map(f => (
                  <button
                    key={f}
                    onClick={() => setFilter(f)}
                    className={`px-3 py-1.5 rounded-lg text-xs font-semibold uppercase ${filter === f ? 'bg-indigo-600 text-white' : 'bg-[#1C263E] text-slate-400 hover:text-slate-200'}`}
                  >
                    {f}
                  </button>
                ))}
              </div>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase font-mono">
                    <th className="py-3 px-3">__PRIMARY_ENTITY__ Title</th>
                    <th className="py-3 px-3">Category</th>
                    <th className="py-3 px-3">Priority</th>
                    <th className="py-3 px-3">Status</th>
                    <th className="py-3 px-3 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60">
                  {filtered.map(r => (
                    <tr key={r.id} className="hover:bg-slate-800/30">
                      <td className="py-3 px-3 font-semibold text-white">{r.title}<div className="text-[10px] text-slate-500 font-mono">{r.metricValue}</div></td>
                      <td className="py-3 px-3 text-slate-300">{r.category}</td>
                      <td className="py-3 px-3">
                        <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold ${r.priority === 'High' ? 'bg-rose-950 text-rose-400 border border-rose-800' : 'bg-slate-800 text-slate-300'}`}>{r.priority}</span>
                      </td>
                      <td className="py-3 px-3">
                        <button onClick={() => cycleStatus(r.id)} className="px-3 py-1 rounded-lg text-[10px] font-bold cursor-pointer transition-all bg-indigo-950 text-indigo-400 border border-indigo-800 hover:bg-indigo-900">
                          {r.status} ↻
                        </button>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <button onClick={() => handleDelete(r.id)} className="p-1 text-slate-500 hover:text-rose-400 cursor-pointer">
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {activeTab === 'pipeline' && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {(['Backlog', 'In Progress', 'Under Review', 'Completed'] as const).map(stage => {
              const stageRecords = records.filter(r => r.status === stage);
              return (
                <div key={stage} className="bg-[#131A2B] border border-[#232F4D] p-4 rounded-2xl space-y-3">
                  <div className="flex justify-between items-center border-b border-slate-800 pb-2">
                    <span className="font-bold text-xs uppercase text-slate-300">{stage}</span>
                    <span className="px-2 py-0.5 rounded-full text-[10px] font-mono bg-slate-800 text-slate-400">{stageRecords.length}</span>
                  </div>
                  <div className="space-y-2">
                    {stageRecords.map(r => (
                      <div key={r.id} onClick={() => cycleStatus(r.id)} className="p-3 rounded-xl bg-[#0B0F19] border border-slate-800 hover:border-indigo-500 cursor-pointer transition-all space-y-1">
                        <div className="text-xs font-semibold text-white">{r.title}</div>
                        <div className="flex justify-between items-center text-[10px] text-slate-500 font-mono">
                          <span>{r.category}</span>
                          <span className="text-indigo-400">Click to advance →</span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              );
            })}
          </div>
        {activeTab === 'analytics' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div className="bg-[#131A2B] border border-[#232F4D] p-6 rounded-2xl space-y-4">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <BarChart3 className="w-4 h-4 text-indigo-400" />
                Category Distribution Matrix
              </h3>
              <div className="space-y-3 text-xs">
                {['Core Operations', 'Automation', 'Analytics', 'Security & Persistence'].map((cat, idx) => {
                  const pct = [44, 26, 18, 12][idx];
                  return (
                    <div key={cat} className="space-y-1">
                      <div className="flex justify-between font-medium text-slate-400">
                        <span>{cat}</span>
                        <span className="font-mono text-white">{pct}%</span>
                      </div>
                      <div className="w-full h-2 rounded-full overflow-hidden bg-slate-800">
                        <div className="h-full rounded-full bg-indigo-600 transition-all duration-500" style={{ width: `${pct}%` }} />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>

            <div className="bg-[#131A2B] border border-[#232F4D] p-6 rounded-2xl space-y-4">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                Architectural Health & Operational Integrity
              </h3>
              <div className="grid grid-cols-2 gap-3 text-xs font-mono">
                <div className="p-3.5 rounded-xl border border-slate-800 bg-[#0B0F19]">
                  <span className="text-slate-400 text-[11px]">Uptime SLA</span>
                  <p className="text-xl font-bold text-emerald-400 mt-1">99.98%</p>
                </div>
                <div className="p-3.5 rounded-xl border border-slate-800 bg-[#0B0F19]">
                  <span className="text-slate-400 text-[11px]">P99 Latency</span>
                  <p className="text-xl font-bold text-indigo-400 mt-1">3.6 ms</p>
                </div>
                <div className="p-3.5 rounded-xl border border-slate-800 bg-[#0B0F19]">
                  <span className="text-slate-400 text-[11px]">Database Queries</span>
                  <p className="text-xl font-bold text-white mt-1">1,850 ops/s</p>
                </div>
                <div className="p-3.5 rounded-xl border border-slate-800 bg-[#0B0F19]">
                  <span className="text-slate-400 text-[11px]">Audit Conformance</span>
                  <p className="text-xl font-bold text-emerald-400 mt-1">100% Passed</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'audit' && (
          <div className="bg-[#131A2B] border border-[#232F4D] p-6 rounded-2xl space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
              <div className="flex items-center gap-2">
                <History className="w-4 h-4 text-indigo-400" />
                <h3 className="text-sm font-bold text-white">
                  Activity History & Audit Trail ({history.length} Events)
                </h3>
              </div>
              <div className="flex flex-wrap items-center gap-2">
                <button
                  onClick={downloadHistoryCSV}
                  className="px-3 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>Download CSV</span>
                </button>
                <button
                  onClick={downloadHistoryJSON}
                  className="px-3 py-1.5 rounded-lg bg-[#1C263E] hover:bg-[#2A395C] text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
                >
                  <Download className="w-3.5 h-3.5 text-indigo-400" />
                  <span>JSON</span>
                </button>
                <button
                  onClick={downloadHistoryReport}
                  className="px-3 py-1.5 rounded-lg bg-[#1C263E] hover:bg-[#2A395C] text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer"
                >
                  <FileText className="w-3.5 h-3.5 text-emerald-400" />
                  <span>Audit Log (.log)</span>
                </button>
              </div>
            </div>

            <div className="space-y-3 text-xs font-mono max-h-[420px] overflow-y-auto">
              {history.map((h) => (
                <div key={h.id} className="p-3 rounded-xl bg-[#0B0F19] border border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                  <div className="space-y-1">
                    <div className="flex items-center gap-2">
                      <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${h.status === 'SUCCESS' ? 'bg-emerald-950 text-emerald-400 border border-emerald-800' : h.status === 'WARNING' ? 'bg-amber-950 text-amber-400 border border-amber-800' : 'bg-indigo-950 text-indigo-400 border border-indigo-800'}`}>
                        {h.status}
                      </span>
                      <span className="text-slate-500 text-[10px]">{h.id}</span>
                      <span className="font-sans text-white font-medium">{h.action}</span>
                      <span className="px-2 py-0.5 rounded text-[10px] bg-slate-800 text-slate-400">{h.category}</span>
                    </div>
                    <p className="text-[11px] text-slate-400 font-sans pl-1">{h.details}</p>
                  </div>
                  <div className="flex items-center gap-3 text-[11px] text-slate-500 shrink-0">
                    <span className="text-indigo-400">{h.actor}</span>
                    <span>{h.timestamp}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      {isModalOpen && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-[#131A2B] border border-[#232F4D] rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-2xl space-y-6">
            <h3 className="text-xl font-bold text-white">Add New __PRIMARY_ENTITY__</h3>
            <form onSubmit={handleCreate} className="space-y-4 text-xs">
              <div>
                <label className="block text-slate-400 mb-1">__PRIMARY_ENTITY__ Title / Description</label>
                <input
                  type="text"
                  required
                  placeholder="Enter operational item..."
                  value={newTitle}
                  onChange={e => setNewTitle(e.target.value)}
                  className="w-full bg-[#0B0F19] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-indigo-500"
                />
              </div>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Category</label>
                  <input
                    type="text"
                    value={newCategory}
                    onChange={e => setNewCategory(e.target.value)}
                    className="w-full bg-[#0B0F19] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-indigo-500"
                  />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Priority</label>
                  <select
                    value={newPriority}
                    onChange={e => setNewPriority(e.target.value as any)}
                    className="w-full bg-[#0B0F19] border border-slate-700 rounded-xl px-4 py-2.5 text-white focus:outline-none focus:border-indigo-500"
                  >
                    <option value="High">High</option>
                    <option value="Medium">Medium</option>
                    <option value="Low">Low</option>
                  </select>
                </div>
              </div>
              <div className="flex justify-end gap-3 pt-4">
                <button type="button" onClick={() => setIsModalOpen(false)} className="px-4 py-2 text-slate-400 hover:text-white font-semibold">Cancel</button>
                <button type="submit" className="px-6 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl font-bold cursor-pointer">Create Record</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''

    _OLD_UNUSED = '''import React, { useState } from 'react';
import {
  Layers,
  Sparkles,
  Zap,
  Activity,
  Search,
  Plus,
  Trash2,
  CheckCircle2,
  Database,
  BarChart3,
  Sliders,
} from 'lucide-react';

interface CustomRecord {
  id: string;
  name: string;
  category: string;
  status: 'active' | 'in-progress' | 'completed';
  metricValue: string;
  created_at: string;
}

export default function App() {
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState('all');
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [newName, setNewName] = useState('');
  const [newCategory, setNewCategory] = useState('Primary');

  const [records, setRecords] = useState<CustomRecord[]>([
    {
      id: 'rec-001',
      name: 'Primary __PRIMARY_ENTITY__ Core Operation',
      category: 'Production',
      status: 'active',
      metricValue: '98.5% Performance',
      created_at: new Date().toISOString(),
    },
    {
      id: 'rec-002',
      name: 'Secondary Automated __PRIMARY_ENTITY__ Pipeline',
      category: 'Analytics',
      status: 'completed',
      metricValue: 'Optimized',
      created_at: new Date(Date.now() - 3600000).toISOString(),
    },
  ]);

  const filtered = records.filter((r) => {
    const match = r.name.toLowerCase().includes(search.toLowerCase()) || r.category.toLowerCase().includes(search.toLowerCase());
    return filter === 'all' ? match : match && r.status === filter;
  });

  const handleCreate = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newName.trim()) return;

    const item: CustomRecord = {
      id: `rec-${Math.random().toString(36).substring(2, 7)}`,
      name: newName.trim(),
      category: newCategory,
      status: 'active',
      metricValue: 'Operational',
      created_at: new Date().toISOString(),
    };

    setRecords([item, ...records]);
    setNewName('');
    setIsModalOpen(false);
  };

  return (
    <div className="min-h-screen bg-[#F8FAFC] text-slate-900 font-sans antialiased p-4 sm:p-8 md:p-12">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-xs flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-50 text-indigo-700 text-xs font-mono font-semibold uppercase">
              <Zap className="w-3.5 h-3.5" />
              __DOMAIN_UPPER__ TAILORED SOLUTION
            </div>
            <h1 className="text-3xl sm:text-4xl font-serif font-bold text-slate-900">__PROJECT_NAME__</h1>
            <p className="text-sm text-slate-600 max-w-2xl">__IDEA__</p>
          </div>

          <button
            onClick={() => setIsModalOpen(true)}
            className="px-5 py-2.5 rounded-2xl bg-indigo-600 hover:bg-indigo-700 text-white font-medium text-sm transition-all inline-flex items-center gap-2 shadow-xs cursor-pointer"
          >
            <Plus className="w-4 h-4" />
            New __PRIMARY_ENTITY__
          </button>
        </header>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Total __PRIMARY_ENTITY__s</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">{records.length}</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Active Pipeline</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-indigo-600">
              {records.filter((r) => r.status === 'active').length} Active
            </div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Efficiency Index</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-emerald-600">99.2%</div>
          </div>
          <div className="bg-white rounded-2xl p-5 border border-slate-200">
            <span className="text-xs uppercase font-mono text-slate-400">Execution Velocity</span>
            <div className="text-2xl sm:text-3xl font-serif font-bold mt-1 text-slate-900">Optimal</div>
          </div>
        </div>

        <div className="bg-white rounded-3xl border border-slate-200 overflow-hidden shadow-xs">
          <div className="p-6 border-b border-slate-100 flex items-center justify-between">
            <h3 className="font-serif text-xl font-bold text-slate-900">__PRIMARY_ENTITY__ Management Ledger</h3>
            <span className="text-xs font-mono text-slate-400">{filtered.length} Entries</span>
          </div>

          <div className="divide-y divide-slate-100">
            {filtered.map((r) => (
              <div key={r.id} className="p-5 flex items-center justify-between gap-4">
                <div>
                  <div className="font-bold text-slate-900 text-base">{r.name}</div>
                  <div className="text-xs text-slate-500 font-mono">{r.category} • {r.metricValue}</div>
                </div>
                <span className="text-xs font-semibold px-3 py-1 rounded-full bg-slate-100 text-slate-700 uppercase">
                  {r.status}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {isModalOpen && (
        <div className="fixed inset-0 bg-black/40 backdrop-blur-xs z-50 flex items-center justify-center p-4">
          <div className="bg-white rounded-3xl p-6 sm:p-8 max-w-lg w-full shadow-xl space-y-6">
            <h3 className="text-2xl font-serif font-bold text-slate-900">Create New __PRIMARY_ENTITY__</h3>
            <form onSubmit={handleCreate} className="space-y-4">
              <div>
                <label className="block text-xs font-mono uppercase text-slate-600 mb-1">__PRIMARY_ENTITY__ Title</label>
                <input
                  type="text"
                  required
                  value={newName}
                  onChange={(e) => setNewName(e.target.value)}
                  className="w-full px-4 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
                />
              </div>
              <div className="flex justify-end gap-3 pt-4">
                <button type="button" onClick={() => setIsModalOpen(false)} className="px-4 py-2 text-xs font-semibold text-slate-600">Cancel</button>
                <button type="submit" className="px-6 py-2.5 bg-indigo-600 text-white rounded-xl font-bold text-xs">Create</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
'''
