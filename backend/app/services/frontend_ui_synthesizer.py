import re
from typing import Dict, Any, List, Optional


class FrontendUISynthesizer:
    """
    Intelligent frontend React UI synthesis engine that generates distinct, rich,
    and domain-tailored interactive web applications for any business requirement.
    Uses clean string templates with explicit token substitution to guarantee 100%
    clean React/JSX syntax without f-string interpolation collisions.
    """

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
    ) -> str:
        domain_normalized = (domain or "").lower().strip()

        if domain_normalized == "fintech":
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

        return (
            template
            .replace("__PROJECT_NAME__", project_name)
            .replace("__IDEA__", idea)
            .replace("__PRIMARY_ENTITY__", primary_entity)
            .replace("__SECONDARY_ENTITY__", secondary_entity)
            .replace("__DOMAIN_CLEAN__", clean_domain)
            .replace("__DOMAIN_UPPER__", clean_domain.upper())
        )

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
    _DYNAMIC_CUSTOM_TEMPLATE = '''import React, { useState } from 'react';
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
