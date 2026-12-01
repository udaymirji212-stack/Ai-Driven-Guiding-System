import React, { useState, useMemo, useEffect } from 'react';
import type { Project } from '../../types/project';
import type { UITheme, UIThemeId } from '../../types/theme';
import type { GeneratedFile } from '../../types/workspace';
import { UI_THEMES } from '../../constants/themes';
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
  ShoppingCart,
  ShoppingBag,
  CreditCard,
  DollarSign,
  Activity,
  Building,
  Utensils,
  Dumbbell,
  Truck,
  GraduationCap,
  CheckCircle2,
  Clock,
  BarChart3,
  ShieldCheck,
  Download,
  Eye,
  X,
  Star,
  Users,
  FileText,
  ArrowUpRight,
  History,
  Palette,
  Lock,
  ArrowLeft,
  ArrowRight,
  Check,
  Sun,
  Moon,
  Loader2,
  ChevronDown,
} from 'lucide-react';

interface LiveProjectPreviewProps {
  project: Project;
  theme: UITheme;
  files: GeneratedFile[];
  onSelectTheme?: (themeId: UIThemeId) => void;
  isApplyingTheme?: boolean;
}

type DomainType =
  | 'ecommerce'
  | 'fintech'
  | 'healthtech'
  | 'realestate'
  | 'restaurant'
  | 'gym'
  | 'hostel_hotel'
  | 'edtech'
  | 'devops'
  | 'logistics'
  | 'crm'
  | 'enterprise';

interface ToastNotification {
  id: string;
  title: string;
  description: string;
  type: 'success' | 'info' | 'warning';
}

export interface HistoryEvent {
  id: string;
  timestamp: string;
  action: string;
  category: string;
  actor: string;
  details: string;
  status: 'SUCCESS' | 'INFO' | 'WARNING';
}

export const LiveProjectPreview: React.FC<LiveProjectPreviewProps> = ({
  project,
  theme,
  files,
  onSelectTheme,
  isApplyingTheme = false,
}) => {
  const [viewport, setViewport] = useState<'desktop' | 'tablet' | 'mobile'>('desktop');
  const [activeTab, setActiveTab] = useState<'core' | 'pipeline' | 'analytics' | 'audit'>('core');
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState<string>('all');
  const [key, setKey] = useState(0); // for reload simulation
  const [toasts, setToasts] = useState<ToastNotification[]>([]);
  const [isThemePanelOpen, setIsThemePanelOpen] = useState(false);
  const [themeModeFilter, setThemeModeFilter] = useState<'all' | 'dark' | 'light'>('all');

  // Cart state for e-commerce
  const [cart, setCart] = useState<{ id: string; name: string; price: number; qty: number }[]>([]);
  const [isCartOpen, setIsCartOpen] = useState(false);
  const [isCheckoutModalOpen, setIsCheckoutModalOpen] = useState(false);

  // Common interactive state
  const [isAddModalOpen, setIsAddModalOpen] = useState(false);
  const [selectedItemDetail, setSelectedItemDetail] = useState<any | null>(null);

  // Form input states
  const [formName, setFormName] = useState('');
  const [formCategory, setFormCategory] = useState('');
  const [formMetric, setFormMetric] = useState('');
  const [formPriority, setFormPriority] = useState<'High' | 'Medium' | 'Low'>('High');

  const palette = theme.palette;
  const isDark = theme.mode === 'dark';
  const isMono = theme.id === 'retro-terminal';

  const showToast = (title: string, description: string, type: 'success' | 'info' | 'warning' = 'success') => {
    const id = Math.random().toString(36).substring(2, 9);
    setToasts((prev) => [...prev, { id, title, description, type }]);
    setTimeout(() => {
      setToasts((prev) => prev.filter((t) => t.id !== id));
    }, 3500);
  };

  // Domain Detection Engine
  const domainInfo = useMemo(() => {
    const text = `${project.name} ${project.business_idea} ${project.expected_features || ''} ${project.main_problem || ''} ${project.target_users || ''}`.toLowerCase();

    if (/e-?commerce|shop|store|product|retail|fashion|cart|marketplace|checkout/i.test(text)) {
      return {
        type: 'ecommerce' as DomainType,
        badge: 'E-COMMERCE & MARKETPLACE',
        primaryEntity: 'Product',
        actionLabel: 'Add Product',
        icon: ShoppingBag,
      };
    }
    if (/fintech|finance|wealth|expense|budget|invoice|payment|bank|crypto|trading|wallet|ledger|cashflow|treasury/i.test(text)) {
      return {
        type: 'fintech' as DomainType,
        badge: 'FINTECH & TREASURY',
        primaryEntity: 'Transaction',
        actionLabel: 'New Transaction',
        icon: DollarSign,
      };
    }
    if (/health|clinic|doctor|patient|hospital|telehealth|ehr|emr|prescription|triage|medical/i.test(text)) {
      return {
        type: 'healthtech' as DomainType,
        badge: 'HEALTHCARE & CLINIC',
        primaryEntity: 'Patient Case',
        actionLabel: 'Book Appointment',
        icon: Activity,
      };
    }
    if (/real estate|property|tenant|landlord|rent|lease|apartment|housing|villa/i.test(text)) {
      return {
        type: 'realestate' as DomainType,
        badge: 'REAL ESTATE & LEASING',
        primaryEntity: 'Listing',
        actionLabel: 'Add Property',
        icon: Building,
      };
    }
    if (/restaurant|cafe|dining|menu|waiter|kitchen|bistro|food pos|table booking/i.test(text)) {
      return {
        type: 'restaurant' as DomainType,
        badge: 'RESTAURANT & FOOD POS',
        primaryEntity: 'Menu Item',
        actionLabel: 'Add Dish',
        icon: Utensils,
      };
    }
    if (/gym|fitness|workout|trainer|exercise|crossfit|yoga/i.test(text)) {
      return {
        type: 'gym' as DomainType,
        badge: 'FITNESS & GYM OPERATIONS',
        primaryEntity: 'Member Pass',
        actionLabel: 'Register Member',
        icon: Dumbbell,
      };
    }
    if (/hostel|hotel|dormitory|dorm|resident|room allocation|warden|mess dues|guest check-in/i.test(text)) {
      return {
        type: 'hostel_hotel' as DomainType,
        badge: 'HOSTEL & HOTEL MANAGEMENT',
        primaryEntity: 'Room Booking',
        actionLabel: 'Check-In Guest',
        icon: Building,
      };
    }
    if (/education|course|student|teacher|quiz|lesson|school|lms|academy/i.test(text)) {
      return {
        type: 'edtech' as DomainType,
        badge: 'EDTECH & LEARNING ACADEMY',
        primaryEntity: 'Course Module',
        actionLabel: 'Publish Module',
        icon: GraduationCap,
      };
    }
    if (/devops|kubernetes|cluster|observability|ci\/cd|uptime|server|monitoring|telemetry/i.test(text)) {
      return {
        type: 'devops' as DomainType,
        badge: 'DEVOPS & CLUSTER SAAS',
        primaryEntity: 'Service Pod',
        actionLabel: 'Deploy Service',
        icon: Zap,
      };
    }
    if (/logistics|fleet|freight|dispatch|shipment|cargo|warehouse|trucking/i.test(text)) {
      return {
        type: 'logistics' as DomainType,
        badge: 'LOGISTICS & FLEET DISPATCH',
        primaryEntity: 'Freight Route',
        actionLabel: 'Dispatch Shipment',
        icon: Truck,
      };
    }
    if (/crm|lead|deal|contact|sales pipeline|forecasting/i.test(text)) {
      return {
        type: 'crm' as DomainType,
        badge: 'CRM & REVENUE PIPELINE',
        primaryEntity: 'Sales Deal',
        actionLabel: 'Create Deal',
        icon: Users,
      };
    }
    return {
      type: 'enterprise' as DomainType,
      badge: 'ENTERPRISE PRODUCTION SUITE',
      primaryEntity: 'Operational Entity',
      actionLabel: 'Add Record',
      icon: Layers,
    };
  }, [project]);

  // Seed initial domain-tailored interactive items
  const [items, setItems] = useState<any[]>(() => {
    switch (domainInfo.type) {
      case 'ecommerce':
        return [
          {
            id: 'PROD-101',
            name: 'Ultra-Comfort Ergonomic Keyboard',
            category: 'Hardware',
            price: 159.99,
            rating: 4.9,
            stock: 38,
            status: 'In Stock',
            badge: 'Bestseller',
            imageIcon: '⌨️',
            updated: '5m ago',
          },
          {
            id: 'PROD-102',
            name: 'Studio Wireless ANC Headphones',
            category: 'Audio',
            price: 249.5,
            rating: 4.8,
            stock: 14,
            status: 'Low Stock',
            badge: 'Trending',
            imageIcon: '🎧',
            updated: '18m ago',
          },
          {
            id: 'PROD-103',
            name: 'Smart 4K IPS Creator Monitor 32"',
            category: 'Displays',
            price: 689.0,
            rating: 4.95,
            stock: 22,
            status: 'In Stock',
            badge: 'Featured',
            imageIcon: '🖥️',
            updated: '1h ago',
          },
          {
            id: 'PROD-104',
            name: 'Precision Bluetooth Travel Mouse',
            category: 'Accessories',
            price: 69.99,
            rating: 4.7,
            stock: 55,
            status: 'In Stock',
            badge: 'Standard',
            imageIcon: '🖱️',
            updated: '3h ago',
          },
        ];
      case 'fintech':
        return [
          {
            id: 'TXN-901',
            name: 'SaaS Client Annual License Retainer',
            category: 'Revenue',
            type: 'income',
            amount: 14500.0,
            status: 'Settled',
            counterparty: 'Acme Global Corp',
            metric: '+$14,500.00',
            date: 'Today, 10:14 AM',
          },
          {
            id: 'TXN-902',
            name: 'Cloud Infrastructure & High-Performance Clusters',
            category: 'Hosting & Ops',
            type: 'expense',
            amount: 2840.5,
            status: 'Settled',
            counterparty: 'AWS Cloud Services',
            metric: '-$2,840.50',
            date: 'Yesterday',
          },
          {
            id: 'TXN-903',
            name: 'Engineering Sprint Payroll Disbursal',
            category: 'Payroll',
            type: 'expense',
            amount: 9800.0,
            status: 'Pending',
            counterparty: 'Direct Bank ACH',
            metric: '-$9,800.00',
            date: 'Oct 28',
          },
          {
            id: 'TXN-904',
            name: 'Enterprise API Integration Milestone',
            category: 'Revenue',
            type: 'income',
            amount: 6200.0,
            status: 'Settled',
            counterparty: 'FinFlow Partners',
            metric: '+$6,200.00',
            date: 'Oct 26',
          },
        ];
      case 'healthtech':
        return [
          {
            id: 'PAT-401',
            name: 'Eleanor Vance (Cardiology Check)',
            category: 'Cardiology',
            severity: 'Routine',
            status: 'Scheduled',
            doctor: 'Dr. Michael Hayes, MD',
            vitals: 'BP: 118/76 • HR: 68 bpm',
            date: 'Today, 2:30 PM',
          },
          {
            id: 'PAT-402',
            name: 'David Chen (Post-Op Surgical Triage)',
            category: 'Surgery Follow-up',
            severity: 'Urgent',
            status: 'In Consultation',
            doctor: 'Dr. Sarah Connor, FACS',
            vitals: 'SpO2: 98% • Temp: 98.6°F',
            date: 'Today, 3:15 PM',
          },
          {
            id: 'PAT-403',
            name: 'Sophia Patel (Emergency Asthmatic Triage)',
            category: 'Pulmonology',
            severity: 'Critical',
            status: 'Under Observation',
            doctor: 'Dr. Alan Grant, MD',
            vitals: 'SpO2: 91% • HR: 110 bpm',
            date: 'Immediate',
          },
          {
            id: 'PAT-404',
            name: 'Marcus Williams (Annual Preventive Lab)',
            category: 'General Practice',
            severity: 'Routine',
            status: 'Completed',
            doctor: 'Dr. Lisa Cuddy, MD',
            vitals: 'All Panels Normal',
            date: 'Yesterday',
          },
        ];
      case 'realestate':
        return [
          {
            id: 'PROP-701',
            name: 'Skyline Penthouse with Panoramic Ocean View',
            category: 'Luxury Residence',
            price: '$4,800 / mo',
            specs: '3 Bed • 3.5 Bath • 2,400 sqft',
            status: 'Available',
            amenities: ['Private Pool', 'Valet', 'Gym', 'High Floor'],
            updated: 'Just listed',
          },
          {
            id: 'PROP-702',
            name: 'Modern Industrial Loft in Arts District',
            category: 'Urban Loft',
            price: '$2,950 / mo',
            specs: '2 Bed • 2 Bath • 1,550 sqft',
            status: 'Under Lease Offer',
            amenities: ['14ft Ceilings', 'EV Charger', 'Balcony'],
            updated: '2h ago',
          },
          {
            id: 'PROP-703',
            name: 'Suburban Villa with Landscaped Garden',
            category: 'Single Family',
            price: '$890,000 Sale',
            specs: '4 Bed • 3 Bath • 3,200 sqft',
            status: 'Available',
            amenities: ['2-Car Garage', 'Smart Home', 'Solar'],
            updated: 'Yesterday',
          },
        ];
      case 'restaurant':
        return [
          {
            id: 'ORD-501',
            name: 'Truffle Ribeye Steak & Rosemary Mash',
            category: 'Main Course',
            price: '$42.00',
            table: 'Table 4',
            status: 'Cooking',
            time: '8m in kitchen',
            server: 'Julian R.',
          },
          {
            id: 'ORD-502',
            name: 'Pan-Seared Chilean Sea Bass',
            category: 'Chef Special',
            price: '$48.50',
            table: 'Table 8',
            status: 'Ready to Serve',
            time: 'Plated',
            server: 'Elena V.',
          },
          {
            id: 'ORD-503',
            name: 'Artisan Burrata Salad & Aged Balsamic',
            category: 'Appetizers',
            price: '$18.00',
            table: 'Table 2',
            status: 'Served',
            time: '15m ago',
            server: 'Julian R.',
          },
        ];
      default:
        return [
          {
            id: 'REC-001',
            name: `${project.name} Production Pipeline`,
            category: 'Core Operations',
            priority: 'High',
            status: 'Completed',
            metric: '99.98% SLA',
            updated: 'Just now',
          },
          {
            id: 'REC-002',
            name: 'Decoupled API Routing & Event Stream',
            category: 'Infrastructure',
            priority: 'High',
            status: 'In Progress',
            metric: '3.8ms Latency',
            updated: '12m ago',
          },
          {
            id: 'REC-003',
            name: 'ACID Database Schema & Relational Models',
            category: 'Persistence',
            priority: 'Medium',
            status: 'Completed',
            metric: 'Verified',
            updated: '1h ago',
          },
          {
            id: 'REC-004',
            name: 'Client State Synchronization Engine',
            category: 'Frontend',
            priority: 'Low',
            status: 'Under Review',
            metric: 'Syncd',
            updated: '3h ago',
          },
        ];
    }
  });

  // Filter items
  const filteredItems = useMemo(() => {
    return items.filter((item) => {
      const matchSearch =
        (item.name || item.id || '').toLowerCase().includes(search.toLowerCase()) ||
        (item.category || '').toLowerCase().includes(search.toLowerCase());
      const matchFilter = filter === 'all' || item.status === filter;
      return matchSearch && matchFilter;
    });
  }, [items, search, filter]);

  // Actions
  const handleAddItem = (e: React.FormEvent) => {
    e.preventDefault();
    if (!formName.trim()) return;

    let newItem: any;
    const num = Math.floor(100 + Math.random() * 900);

    if (domainInfo.type === 'ecommerce') {
      newItem = {
        id: `PROD-${num}`,
        name: formName.trim(),
        category: formCategory.trim() || 'Electronics',
        price: parseFloat(formMetric) || 99.0,
        rating: 5.0,
        stock: 25,
        status: 'In Stock',
        badge: 'New Arrival',
        imageIcon: '✨',
        updated: 'Just now',
      };
    } else if (domainInfo.type === 'fintech') {
      const isIncome = formPriority === 'High';
      const amount = parseFloat(formMetric) || 2500.0;
      newItem = {
        id: `TXN-${num}`,
        name: formName.trim(),
        category: formCategory.trim() || 'Operational',
        type: isIncome ? 'income' : 'expense',
        amount,
        status: 'Settled',
        counterparty: 'Direct Transfer',
        metric: `${isIncome ? '+' : '-'}$${amount.toLocaleString()}`,
        date: 'Just now',
      };
    } else if (domainInfo.type === 'healthtech') {
      newItem = {
        id: `PAT-${num}`,
        name: formName.trim(),
        category: formCategory.trim() || 'General Consultation',
        severity: formPriority === 'High' ? 'Critical' : formPriority === 'Medium' ? 'Urgent' : 'Routine',
        status: 'Scheduled',
        doctor: 'Attending Physician',
        vitals: 'Vitals Stable',
        date: 'Today, Next Slot',
      };
    } else {
      newItem = {
        id: `REC-${num}`,
        name: formName.trim(),
        category: formCategory.trim() || 'Operations',
        priority: formPriority,
        status: 'In Progress',
        metric: formMetric || 'Active',
        updated: 'Just now',
      };
    }

    setItems([newItem, ...items]);
    setFormName('');
    setFormCategory('');
    setFormMetric('');
    setIsAddModalOpen(false);
    showToast('Record Created', `${formName.trim()} has been saved and published.`);
    addHistoryEvent('Entity Created', 'Operations', `Created ${domainInfo.primaryEntity}: ${formName.trim()} (${formCategory || 'General'})`, 'Admin User', 'SUCCESS');
  };

  const handleDeleteItem = (id: string, name: string) => {
    setItems((prev) => prev.filter((i) => i.id !== id));
    showToast('Item Removed', `${name} has been removed from active database.`, 'info');
    addHistoryEvent('Entity Removed', 'Operations', `Deleted ${id} (${name}) from active database`, 'Admin User', 'WARNING');
  };

  const handleCycleStatus = (id: string) => {
    setItems((prev) =>
      prev.map((item) => {
        if (item.id === id) {
          let nextStatus = 'Completed';
          if (item.status === 'Completed') nextStatus = 'In Progress';
          else if (item.status === 'In Progress') nextStatus = 'Under Review';
          else if (item.status === 'Under Review') nextStatus = 'Completed';
          else if (item.status === 'Scheduled') nextStatus = 'In Consultation';
          else if (item.status === 'In Consultation') nextStatus = 'Completed';
          else if (item.status === 'Cooking') nextStatus = 'Ready to Serve';
          else if (item.status === 'Ready to Serve') nextStatus = 'Served';
          else if (item.status === 'In Stock') nextStatus = 'Low Stock';
          else if (item.status === 'Low Stock') nextStatus = 'Out of Stock';
          else if (item.status === 'Out of Stock') nextStatus = 'In Stock';

          showToast('Status Advanced', `${item.name} ➔ ${nextStatus}`);
          addHistoryEvent('Status Transition', 'Lifecycle', `Advanced status of ${item.name} ➔ ${nextStatus}`, 'Operations User', 'SUCCESS');
          return { ...item, status: nextStatus };
        }
        return item;
      })
    );
  };

  const handleAddToCart = (item: any) => {
    setCart((prev) => {
      const existing = prev.find((c) => c.id === item.id);
      if (existing) {
        return prev.map((c) => (c.id === item.id ? { ...c, qty: c.qty + 1 } : c));
      }
      return [...prev, { id: item.id, name: item.name, price: item.price, qty: 1 }];
    });
    showToast('Added to Cart', `${item.name} added to your basket.`);
    addHistoryEvent('Item Added to Cart', 'Storefront', `Added 1x ${item.name} ($${item.price.toFixed(2)}) to cart`, 'Customer', 'INFO');
  };

  const cartTotal = useMemo(() => {
    return cart.reduce((sum, item) => sum + item.price * item.qty, 0);
  }, [cart]);

  const handleCompleteCheckout = () => {
    const totalAmount = cartTotal;
    const totalCount = cart.reduce((s, i) => s + i.qty, 0);
    setIsCheckoutModalOpen(false);
    setIsCartOpen(false);
    setCart([]);
    showToast('Order Confirmed! 🎉', `Order #BM-${Math.floor(1000 + Math.random() * 9000)} placed successfully.`);
    addHistoryEvent('Order Checkout Completed', 'Finance', `Order placed for total $${totalAmount.toFixed(2)} with ${totalCount} items`, 'Customer', 'SUCCESS');
  };

  const handleExportCSV = () => {
    let csv = 'data:text/csv;charset=utf-8,ID,Name,Category,Status,Metric\n';
    items.forEach((i) => {
      csv += `"${i.id}","${i.name || ''}","${i.category || ''}","${i.status || ''}","${i.price || i.metric || i.vitals || ''}"\n`;
    });
    const link = document.createElement('a');
    link.setAttribute('href', encodeURI(csv));
    link.setAttribute('download', `${project.name.toLowerCase().replace(/\s+/g, '_')}_export.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    showToast('CSV Export Ready', 'Report downloaded successfully.');
    addHistoryEvent('CSV Data Export', 'Reporting', `Exported dataset of ${items.length} records to CSV`, 'Current User', 'SUCCESS');
  };

  const handleExportJSON = () => {
    const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(items, null, 2));
    const link = document.createElement('a');
    link.setAttribute('href', dataStr);
    link.setAttribute('download', `${project.name.toLowerCase().replace(/\s+/g, '_')}_dataset.json`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    showToast('JSON Dataset Export Ready', 'Export file generated.');
    addHistoryEvent('JSON Data Export', 'Reporting', `Exported full JSON payload of ${items.length} records`, 'Current User', 'SUCCESS');
  };

  // History State with LocalStorage Persistence
  const [historySearch, setHistorySearch] = useState('');
  const [historyFilter, setHistoryFilter] = useState<'all' | 'SUCCESS' | 'INFO' | 'WARNING'>('all');

  const [history, setHistory] = useState<HistoryEvent[]>(() => {
    const storageKey = `bm_site_history_${project.id}`;
    const saved = localStorage.getItem(storageKey);
    if (saved) {
      try {
        return JSON.parse(saved);
      } catch {
        // ignore
      }
    }
    return [
      {
        id: 'HIST-001',
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
        action: 'Website Initialized',
        category: 'System',
        actor: 'BuildMind Platform',
        details: `${project.name} live workstation generated with ${files.length} production files.`,
        status: 'SUCCESS',
      },
      {
        id: 'HIST-002',
        timestamp: new Date(Date.now() - 180000).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
        action: 'Design System Configured',
        category: 'Styling',
        actor: 'Design Engine',
        details: `Theme "${theme.name}" (${theme.mode} mode) applied.`,
        status: 'INFO',
      },
      {
        id: 'HIST-003',
        timestamp: new Date(Date.now() - 360000).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
        action: 'Domain Dataset Seeded',
        category: 'Data Layer',
        actor: 'State Synchronizer',
        details: `Initial records seeded for ${domainInfo.primaryEntity} domain.`,
        status: 'SUCCESS',
      },
    ];
  });

  useEffect(() => {
    const storageKey = `bm_site_history_${project.id}`;
    localStorage.setItem(storageKey, JSON.stringify(history));
  }, [history, project.id]);

  const addHistoryEvent = (
    action: string,
    category: string,
    details: string,
    actor: string = 'Current User',
    status: 'SUCCESS' | 'INFO' | 'WARNING' = 'SUCCESS'
  ) => {
    const newEvt: HistoryEvent = {
      id: `HIST-${Math.floor(100 + Math.random() * 900)}`,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
      action,
      category,
      actor,
      details,
      status,
    };
    setHistory((prev) => [newEvt, ...prev]);
  };

  const filteredHistory = useMemo(() => {
    return history.filter((h) => {
      const matchSearch =
        h.action.toLowerCase().includes(historySearch.toLowerCase()) ||
        h.details.toLowerCase().includes(historySearch.toLowerCase()) ||
        h.category.toLowerCase().includes(historySearch.toLowerCase()) ||
        h.actor.toLowerCase().includes(historySearch.toLowerCase());
      const matchFilter = historyFilter === 'all' || h.status === historyFilter;
      return matchSearch && matchFilter;
    });
  }, [history, historySearch, historyFilter]);

  const handleDownloadHistoryCSV = () => {
    let csv = 'data:text/csv;charset=utf-8,Event ID,Timestamp,Action,Category,Actor,Details,Status\n';
    history.forEach((h) => {
      csv += `"${h.id}","${h.timestamp}","${h.action.replace(/"/g, '""')}","${h.category.replace(/"/g, '""')}","${h.actor.replace(/"/g, '""')}","${h.details.replace(/"/g, '""')}","${h.status}"\n`;
    });
    const link = document.createElement('a');
    link.setAttribute('href', encodeURI(csv));
    link.setAttribute('download', `${project.name.toLowerCase().replace(/\s+/g, '_')}_history.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    showToast('History CSV Downloaded', 'The complete activity history has been downloaded as CSV.');
  };

  const handleDownloadHistoryJSON = () => {
    const payload = {
      project_id: project.id,
      project_name: project.name,
      exported_at: new Date().toISOString(),
      total_events: history.length,
      history,
    };
    const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(payload, null, 2));
    const link = document.createElement('a');
    link.setAttribute('href', dataStr);
    link.setAttribute('download', `${project.name.toLowerCase().replace(/\s+/g, '_')}_history.json`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    showToast('History JSON Downloaded', 'The complete activity history has been downloaded as JSON.');
  };

  const handleDownloadHistoryReport = () => {
    let report = `================================================================================\n`;
    report += `BUILDMIND ENTERPRISE AUDIT & ACTIVITY HISTORY REPORT\n`;
    report += `Project Name: ${project.name}\n`;
    report += `Domain: ${domainInfo.badge}\n`;
    report += `Generated At: ${new Date().toLocaleString()}\n`;
    report += `Total Recorded Events: ${history.length}\n`;
    report += `================================================================================\n\n`;

    history.forEach((h) => {
      report += `[${h.id}] ${h.timestamp} | ${h.status.padEnd(7)} | ${h.category} | Actor: ${h.actor}\n`;
      report += `  Action:  ${h.action}\n`;
      report += `  Details: ${h.details}\n`;
      report += `--------------------------------------------------------------------------------\n`;
    });

    report += `\n[END OF AUDIT LOG - HASH VERIFIED]\n`;
    const dataStr = 'data:text/plain;charset=utf-8,' + encodeURIComponent(report);
    const link = document.createElement('a');
    link.setAttribute('href', dataStr);
    link.setAttribute('download', `${project.name.toLowerCase().replace(/\s+/g, '_')}_audit_report.log`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    showToast('Audit Log Downloaded', 'The activity history report (.log) has been downloaded.');
  };

  const handleClearHistory = () => {
    const resetEvent: HistoryEvent = {
      id: 'HIST-001',
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
      action: 'History Log Reset',
      category: 'System',
      actor: 'Admin User',
      details: 'The activity audit history was archived and reset by the administrator.',
      status: 'INFO',
    };
    setHistory([resetEvent]);
    showToast('History Cleared', 'Activity history has been reset.');
  };

  const viewportWidthClass = {
    desktop: 'w-full',
    tablet: 'max-w-[768px]',
    mobile: 'max-w-[390px]',
  }[viewport];

  return (
    <div className="flex flex-col h-full bg-[#18181B] rounded-2xl overflow-hidden border border-[#27272A] shadow-2xl relative">
      {/* Toast Notification Container */}
      <div className="absolute top-14 right-6 z-50 flex flex-col gap-2 pointer-events-none">
        {toasts.map((toast) => (
          <div
            key={toast.id}
            className="pointer-events-auto flex items-start gap-3 bg-zinc-900/95 border border-zinc-700/80 backdrop-blur-md text-white p-3.5 rounded-xl shadow-2xl text-xs max-w-sm animate-in fade-in slide-in-from-top-2 duration-200"
          >
            <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
            <div className="space-y-0.5">
              <p className="font-semibold">{toast.title}</p>
              <p className="text-zinc-400 text-[11px] leading-relaxed">{toast.description}</p>
            </div>
          </div>
        ))}
      </div>

      {/* Google Chrome-style Browser Window Header */}
      <div className="bg-[#202124] border-b border-[#3C4043]/60 select-none font-sans">
        {/* Chrome Tab Strip */}
        <div className="px-3 pt-2 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <div className="flex space-x-1.5 shrink-0 pl-1">
              <span className="w-3 h-3 rounded-full bg-[#FF5F56] border border-[#E0443E]/50 inline-block" />
              <span className="w-3 h-3 rounded-full bg-[#FFBD2E] border border-[#DEA123]/50 inline-block" />
              <span className="w-3 h-3 rounded-full bg-[#27C93F] border border-[#1AAB29]/50 inline-block" />
            </div>

            {/* Active Chrome Tab */}
            <div className="flex items-center gap-1">
              <div className="bg-[#35363A] text-zinc-100 rounded-t-xl px-3.5 py-2 flex items-center gap-2 text-xs min-w-[170px] max-w-[260px] border-t border-x border-white/5 shadow-xs">
                <span
                  className="w-2.5 h-2.5 rounded-full shrink-0"
                  style={{ backgroundColor: palette.primary }}
                />
                <span className="truncate font-medium text-[11px]">{project.name}</span>
                <X className="w-3 h-3 text-zinc-400 ml-auto shrink-0 opacity-70" />
              </div>
              <button
                type="button"
                onClick={() => setKey((k) => k + 1)}
                title="Refresh tab"
                className="p-1.5 rounded-full text-zinc-400 hover:text-white hover:bg-white/10 transition-colors cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>

          {isApplyingTheme && (
            <div className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-indigo-500/20 text-indigo-300 text-[10px] font-mono mb-1">
              <Loader2 className="w-3 h-3 animate-spin" />
              <span>Syncing theme to code...</span>
            </div>
          )}
        </div>

        {/* Chrome Navigation & Omnibox Toolbar */}
        <div className="bg-[#35363A] px-3 py-2 flex flex-wrap items-center justify-between gap-2.5 text-xs">
          <div className="flex items-center space-x-1">
            <button
              type="button"
              onClick={() => setActiveTab('core')}
              title="Back"
              className="p-1.5 rounded-full text-zinc-300 hover:text-white hover:bg-white/10 transition-colors cursor-pointer"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
            </button>
            <button
              type="button"
              title="Forward"
              className="p-1.5 rounded-full text-zinc-500 hover:text-zinc-300 hover:bg-white/5 transition-colors cursor-pointer"
            >
              <ArrowRight className="w-3.5 h-3.5" />
            </button>
            <button
              type="button"
              onClick={() => setKey((k) => k + 1)}
              title="Reload Preview"
              className="p-1.5 rounded-full text-zinc-300 hover:text-white hover:bg-white/10 transition-colors cursor-pointer"
            >
              <RotateCw className="w-3.5 h-3.5" />
            </button>
          </div>

          {/* Chrome Omnibox (Address Bar) */}
          <div className="flex-1 min-w-[200px] max-w-xl mx-auto hidden sm:flex items-center bg-[#202124] border border-[#4A4D51]/70 rounded-full px-3.5 py-1 text-[11px] text-zinc-200 font-mono shadow-inner">
            <Lock className="w-3 h-3 text-emerald-400 mr-2 shrink-0" />
            <span className="truncate">
              https://{project.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'app'}.buildmind.local
            </span>
            <span className="ml-auto pl-3 text-[10px] text-zinc-400 font-sans shrink-0">
              {domainInfo.badge} • {files.length} Files
            </span>
          </div>

          {/* Viewport Width Controls & Chrome Theme Switcher */}
          <div className="flex items-center space-x-2">
            <div className="bg-[#202124] p-0.5 rounded-full border border-[#4A4D51]/60 flex items-center space-x-0.5">
              <button
                type="button"
                onClick={() => setViewport('desktop')}
                className={`p-1.5 rounded-full text-xs cursor-pointer ${
                  viewport === 'desktop' ? 'bg-[#3C4043] text-white' : 'text-zinc-400 hover:text-white'
                }`}
                title="Desktop View (100%)"
              >
                <Laptop className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => setViewport('tablet')}
                className={`p-1.5 rounded-full text-xs cursor-pointer ${
                  viewport === 'tablet' ? 'bg-[#3C4043] text-white' : 'text-zinc-400 hover:text-white'
                }`}
                title="Tablet View (768px)"
              >
                <Tablet className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => setViewport('mobile')}
                className={`p-1.5 rounded-full text-xs cursor-pointer ${
                  viewport === 'mobile' ? 'bg-[#3C4043] text-white' : 'text-zinc-400 hover:text-white'
                }`}
                title="Mobile View (390px)"
              >
                <Smartphone className="w-3.5 h-3.5" />
              </button>
            </div>

            {/* Chrome Customize Theme Toolbar Button */}
            <button
              type="button"
              onClick={() => setIsThemePanelOpen((prev) => !prev)}
              title="Customize Chrome Theme"
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-[11px] font-medium border transition-all cursor-pointer ${
                isThemePanelOpen
                  ? 'bg-indigo-600 text-white border-indigo-400 shadow-sm'
                  : 'bg-[#202124] text-zinc-100 border-[#4A4D51] hover:bg-[#2B2C30]'
              }`}
            >
              <Palette className="w-3.5 h-3.5 shrink-0" style={{ color: isThemePanelOpen ? '#FFFFFF' : palette.primary }} />
              <span className="hidden md:inline">Themes: {theme.name}</span>
              <span className="md:hidden">Themes</span>
              <ChevronDown className={`w-3 h-3 transition-transform ${isThemePanelOpen ? 'rotate-180' : ''}`} />
            </button>
          </div>
        </div>
      </div>

      {/* Main Browser Content + Chrome Customize Side Panel */}
      <div className="flex flex-1 min-h-[640px] bg-[#121214] overflow-hidden relative">
        {/* Main Sandbox Frame Container */}
        <div className="flex-1 overflow-y-auto bg-[#121214] p-3 sm:p-5 flex justify-center items-start relative">
        <div
          key={key}
          className={`${viewportWidthClass} rounded-2xl overflow-hidden shadow-2xl transition-all duration-300 border flex flex-col`}
          style={{
            backgroundColor: palette.background,
            borderColor: palette.border,
            color: palette.text,
            fontFamily: isMono ? '"JetBrains Mono", monospace' : 'inherit',
          }}
        >
          {/* Top Banner inside Preview App */}
          <div className="p-5 sm:p-7 space-y-6 flex-1 flex flex-col">
            {/* Header */}
            <header
              className="rounded-2xl p-6 shadow-md flex flex-col md:flex-row md:items-center justify-between gap-5 transition-all"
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
                    className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-mono font-semibold uppercase tracking-wider border shadow-2xs"
                    style={{
                      backgroundColor: palette.badgeBg,
                      color: palette.badgeText,
                      borderColor: palette.badgeBorder || palette.border,
                    }}
                  >
                    <domainInfo.icon className="w-3.5 h-3.5" />
                    {domainInfo.badge}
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
                    {project.preferred_tech_stack.split('+')[0].trim()}
                  </span>
                </div>

                <h1 className="text-2xl sm:text-3xl font-bold tracking-tight" style={{ color: palette.text }}>
                  {project.name}
                </h1>
                <p className="text-xs sm:text-sm max-w-2xl leading-relaxed opacity-85" style={{ color: palette.textMuted }}>
                  {project.business_idea}
                </p>
              </div>

              {/* Action Buttons */}
              <div className="flex flex-wrap items-center gap-2.5 shrink-0">
                {domainInfo.type === 'ecommerce' && (
                  <button
                    type="button"
                    onClick={() => setIsCartOpen(!isCartOpen)}
                    className="relative px-3.5 py-2 rounded-xl text-xs font-semibold flex items-center gap-2 border transition-all cursor-pointer"
                    style={{
                      backgroundColor: palette.cardBg,
                      borderColor: palette.border,
                      color: palette.text,
                    }}
                  >
                    <ShoppingCart className="w-3.5 h-3.5" />
                    <span>Cart</span>
                    {cart.length > 0 && (
                      <span
                        className="px-1.5 py-0.5 rounded-full text-[10px] font-bold text-white"
                        style={{ backgroundColor: palette.primary }}
                      >
                        {cart.reduce((s, i) => s + i.qty, 0)}
                      </span>
                    )}
                  </button>
                )}

                <button
                  type="button"
                  onClick={() => setIsAddModalOpen(true)}
                  className="px-4 py-2.5 rounded-xl text-xs font-semibold flex items-center gap-2 shadow-sm transition-all cursor-pointer hover:opacity-90"
                  style={{
                    backgroundColor: palette.buttonBg,
                    color: palette.buttonText,
                  }}
                >
                  <Plus className="w-3.5 h-3.5" />
                  <span>{domainInfo.actionLabel}</span>
                </button>

                <button
                  type="button"
                  onClick={() => setActiveTab('audit')}
                  title="View and Download Website Activity History"
                  className="px-3 py-2 rounded-xl text-xs font-semibold flex items-center gap-1.5 border transition-all cursor-pointer hover:opacity-90"
                  style={{
                    backgroundColor: palette.cardBg,
                    borderColor: palette.border,
                    color: palette.text,
                  }}
                >
                  <History className="w-3.5 h-3.5 text-indigo-400" />
                  <span>History</span>
                  <span
                    className="px-1.5 py-0.2 rounded-full text-[10px] font-mono font-bold"
                    style={{
                      backgroundColor: palette.badgeBg,
                      color: palette.badgeText,
                    }}
                  >
                    {history.length}
                  </span>
                </button>

                <div className="flex items-center space-x-1">
                  <button
                    type="button"
                    onClick={handleExportCSV}
                    title="Export Dataset CSV"
                    className="p-2 rounded-xl border text-xs cursor-pointer transition-colors hover:opacity-80"
                    style={{
                      backgroundColor: palette.cardBg,
                      borderColor: palette.border,
                      color: palette.textMuted,
                    }}
                  >
                    <Download className="w-3.5 h-3.5" />
                  </button>
                  <button
                    type="button"
                    onClick={handleExportJSON}
                    title="Export Dataset JSON"
                    className="p-2 rounded-xl border text-xs font-mono cursor-pointer transition-colors hover:opacity-80"
                    style={{
                      backgroundColor: palette.cardBg,
                      borderColor: palette.border,
                      color: palette.textMuted,
                    }}
                  >
                    JSON
                  </button>
                </div>
              </div>
            </header>

            {/* Metrics Dashboard */}
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3.5">
              <div
                className="p-4 rounded-2xl border shadow-xs"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>Total Entities</span>
                  <Layers className="w-4 h-4" style={{ color: palette.primary }} />
                </div>
                <div className="text-xl sm:text-2xl font-bold mt-2" style={{ color: palette.text }}>
                  {items.length}
                </div>
                <div className="text-[11px] font-mono mt-1 text-emerald-500 flex items-center gap-1">
                  <ArrowUpRight className="w-3 h-3" />
                  Active Records
                </div>
              </div>

              <div
                className="p-4 rounded-2xl border shadow-xs"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>System State</span>
                  <Zap className="w-4 h-4" style={{ color: palette.secondary }} />
                </div>
                <div className="text-xl sm:text-2xl font-bold mt-2 text-emerald-400">
                  99.98%
                </div>
                <div className="text-[11px] font-mono mt-1" style={{ color: palette.textMuted }}>
                  Optimal Performance
                </div>
              </div>

              <div
                className="p-4 rounded-2xl border shadow-xs"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>Completion Rate</span>
                  <CheckCircle2 className="w-4 h-4" style={{ color: palette.primary }} />
                </div>
                <div className="text-xl sm:text-2xl font-bold mt-2" style={{ color: palette.text }}>
                  {Math.round(
                    (items.filter((i) => i.status === 'Completed' || i.status === 'Settled' || i.status === 'Served' || i.status === 'In Stock').length /
                      (items.length || 1)) *
                      100
                  )}
                  %
                </div>
                <div className="text-[11px] font-mono mt-1" style={{ color: palette.textMuted }}>
                  Verified Pipelines
                </div>
              </div>

              <div
                className="p-4 rounded-2xl border shadow-xs"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                  color: palette.text,
                }}
              >
                <div className="flex items-center justify-between text-xs" style={{ color: palette.textMuted }}>
                  <span>Visual Theme</span>
                  <Sparkles className="w-4 h-4" style={{ color: palette.primary }} />
                </div>
                <div className="text-sm font-bold mt-2 capitalize truncate" style={{ color: palette.text }}>
                  {theme.name}
                </div>
                <div className="text-[11px] font-mono mt-1" style={{ color: palette.textMuted }}>
                  {isDark ? 'Dark Mode' : 'Light Mode'}
                </div>
              </div>
            </div>

            {/* Navigation Tabs Bar */}
            <div className="flex items-center border-b space-x-1" style={{ borderColor: palette.border }}>
              {[
                { id: 'core', label: `Operations & ${domainInfo.primaryEntity}s`, icon: Layers },
                { id: 'pipeline', label: 'Workflow & Lifecycle Pipeline', icon: Clock },
                { id: 'analytics', label: 'Performance Analytics', icon: BarChart3 },
                { id: 'audit', label: 'Activity Audit Trail', icon: FileText },
              ].map((tab) => {
                const TabIcon = tab.icon;
                const isActive = activeTab === tab.id;
                return (
                  <button
                    key={tab.id}
                    onClick={() => setActiveTab(tab.id as any)}
                    className="flex items-center gap-1.5 px-3.5 py-2.5 text-xs font-semibold cursor-pointer border-b-2 transition-all"
                    style={{
                      borderBottomColor: isActive ? palette.primary : 'transparent',
                      color: isActive ? (isDark ? '#FFFFFF' : palette.primary) : palette.textMuted,
                    }}
                  >
                    <TabIcon className="w-3.5 h-3.5" />
                    <span>{tab.label}</span>
                  </button>
                );
              })}
            </div>

            {/* TAB 1: CORE MODULE */}
            {activeTab === 'core' && (
              <div className="space-y-4">
                {/* Search & Filtering Controls */}
                <div
                  className="p-3 rounded-2xl border flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-3 shadow-2xs"
                  style={{
                    backgroundColor: palette.surface,
                    borderColor: palette.border,
                  }}
                >
                  <div className="relative flex-1">
                    <Search className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2" style={{ color: palette.textMuted }} />
                    <input
                      type="text"
                      value={search}
                      onChange={(e) => setSearch(e.target.value)}
                      placeholder={`Search ${domainInfo.primaryEntity}s by name or category...`}
                      className="w-full pl-9 pr-3 py-1.5 rounded-xl text-xs border outline-none font-sans"
                      style={{
                        backgroundColor: palette.background,
                        borderColor: palette.border,
                        color: palette.text,
                      }}
                    />
                  </div>

                  <div className="flex items-center space-x-1.5 overflow-x-auto text-xs">
                    {['all', 'In Stock', 'Settled', 'Completed', 'In Progress', 'Scheduled'].map((st) => (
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

                {/* E-Commerce Product Grid Display */}
                {domainInfo.type === 'ecommerce' ? (
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                    {filteredItems.map((prod) => (
                      <div
                        key={prod.id}
                        className="rounded-2xl border p-4 flex flex-col justify-between shadow-xs transition-all hover:scale-[1.01]"
                        style={{
                          backgroundColor: palette.cardBg,
                          borderColor: palette.border,
                        }}
                      >
                        <div className="space-y-3">
                          <div className="flex items-start justify-between">
                            <span className="text-3xl p-2 rounded-xl bg-black/10 inline-block">{prod.imageIcon}</span>
                            <span
                              className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold border"
                              style={{
                                backgroundColor: palette.badgeBg,
                                color: palette.badgeText,
                                borderColor: palette.badgeBorder || palette.border,
                              }}
                            >
                              {prod.badge}
                            </span>
                          </div>

                          <div>
                            <span className="text-[10px] font-mono uppercase tracking-wider" style={{ color: palette.textMuted }}>
                              {prod.category} • {prod.id}
                            </span>
                            <h3 className="text-sm font-bold mt-0.5 line-clamp-1" style={{ color: palette.text }}>
                              {prod.name}
                            </h3>
                          </div>

                          <div className="flex items-center gap-1 text-xs text-amber-400">
                            <Star className="w-3.5 h-3.5 fill-amber-400" />
                            <span className="font-semibold">{prod.rating}</span>
                            <span className="text-[11px] opacity-60">({prod.stock} in stock)</span>
                          </div>
                        </div>

                        <div className="pt-4 border-t mt-4 flex items-center justify-between" style={{ borderColor: palette.border }}>
                          <span className="text-base font-bold" style={{ color: palette.text }}>
                            ${prod.price.toFixed(2)}
                          </span>

                          <button
                            type="button"
                            onClick={() => handleAddToCart(prod)}
                            className="px-3 py-1.5 rounded-xl text-xs font-semibold flex items-center gap-1.5 shadow-xs transition-all cursor-pointer hover:opacity-90"
                            style={{
                              backgroundColor: palette.buttonBg,
                              color: palette.buttonText,
                            }}
                          >
                            <ShoppingCart className="w-3 h-3" />
                            <span>Add</span>
                          </button>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  /* Standard Modern Domain Records Table */
                  <div
                    className="rounded-2xl border overflow-hidden shadow-xs"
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
                      <span>{domainInfo.primaryEntity} Identification</span>
                      <span>Attributes & Lifecycle</span>
                      <span className="text-right">Actions</span>
                    </div>

                    <div className="divide-y" style={{ borderColor: palette.border }}>
                      {filteredItems.map((item) => (
                        <div
                          key={item.id}
                          className="p-4 sm:p-4.5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 transition-colors hover:opacity-95"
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
                                {item.name}
                              </h4>
                            </div>

                            <div className="flex items-center space-x-3 text-xs" style={{ color: palette.textMuted }}>
                              <span>{item.category || 'General'}</span>
                              <span>•</span>
                              <span>{item.updated || item.date || 'Active'}</span>
                              {item.doctor && (
                                <>
                                  <span>•</span>
                                  <span className="text-indigo-400">{item.doctor}</span>
                                </>
                              )}
                              {item.specs && (
                                <>
                                  <span>•</span>
                                  <span>{item.specs}</span>
                                </>
                              )}
                            </div>
                          </div>

                          <div className="flex items-center space-x-3 shrink-0">
                            {item.metric && (
                              <span className="font-mono text-xs font-semibold" style={{ color: palette.text }}>
                                {item.metric}
                              </span>
                            )}
                            {item.price && (
                              <span className="font-mono text-xs font-bold" style={{ color: palette.text }}>
                                {typeof item.price === 'number' ? `$${item.price.toFixed(2)}` : item.price}
                              </span>
                            )}

                            <button
                              type="button"
                              onClick={() => handleCycleStatus(item.id)}
                              className="px-2.5 py-1 rounded-lg text-[11px] font-mono font-semibold border cursor-pointer transition-all hover:scale-105"
                              style={{
                                backgroundColor: palette.badgeBg,
                                color: palette.badgeText,
                                borderColor: palette.badgeBorder || palette.border,
                              }}
                            >
                              {item.status} ↻
                            </button>

                            <button
                              type="button"
                              onClick={() => setSelectedItemDetail(item)}
                              title="Inspect Record"
                              className="p-1.5 rounded-lg text-zinc-400 hover:text-white hover:bg-white/10 transition-colors cursor-pointer"
                            >
                              <Eye className="w-3.5 h-3.5" />
                            </button>

                            <button
                              type="button"
                              onClick={() => handleDeleteItem(item.id, item.name)}
                              title="Delete Item"
                              className="p-1.5 rounded-lg text-zinc-400 hover:text-red-400 hover:bg-red-500/10 transition-colors cursor-pointer"
                            >
                              <Trash2 className="w-3.5 h-3.5" />
                            </button>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}

            {/* TAB 2: WORKFLOW & KANBAN PIPELINE */}
            {activeTab === 'pipeline' && (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                {['Pending', 'In Progress', 'Under Review', 'Completed'].map((stage) => {
                  const stageItems = items.filter((i) => {
                    if (stage === 'Pending') return i.status === 'Pending' || i.status === 'Scheduled';
                    if (stage === 'In Progress') return i.status === 'In Progress' || i.status === 'In Stock' || i.status === 'Cooking';
                    if (stage === 'Under Review') return i.status === 'Under Review' || i.status === 'Low Stock' || i.status === 'Ready to Serve';
                    return i.status === 'Completed' || i.status === 'Settled' || i.status === 'Served' || i.status === 'Available';
                  });

                  return (
                    <div
                      key={stage}
                      className="rounded-2xl border p-4 space-y-3 flex flex-col"
                      style={{
                        backgroundColor: palette.cardBg,
                        borderColor: palette.border,
                      }}
                    >
                      <div className="flex items-center justify-between border-b pb-2.5" style={{ borderColor: palette.border }}>
                        <span className="font-bold text-xs uppercase tracking-wider" style={{ color: palette.text }}>
                          {stage}
                        </span>
                        <span
                          className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold"
                          style={{
                            backgroundColor: palette.badgeBg,
                            color: palette.badgeText,
                          }}
                        >
                          {stageItems.length}
                        </span>
                      </div>

                      <div className="space-y-2 flex-1 overflow-y-auto max-h-[360px]">
                        {stageItems.map((item) => (
                          <div
                            key={item.id}
                            onClick={() => handleCycleStatus(item.id)}
                            className="p-3 rounded-xl border text-xs space-y-1.5 cursor-pointer transition-all hover:scale-[1.02]"
                            style={{
                              backgroundColor: palette.surface,
                              borderColor: palette.border,
                            }}
                          >
                            <div className="flex items-center justify-between text-[10px] font-mono" style={{ color: palette.textMuted }}>
                              <span>{item.id}</span>
                              <span className="text-emerald-400">Advance →</span>
                            </div>
                            <h5 className="font-semibold line-clamp-2" style={{ color: palette.text }}>
                              {item.name}
                            </h5>
                            <div className="text-[11px]" style={{ color: palette.textMuted }}>
                              {item.category}
                            </div>
                          </div>
                        ))}

                        {stageItems.length === 0 && (
                          <div className="text-center py-8 text-xs font-mono opacity-50">
                            No entities in {stage}
                          </div>
                        )}
                      </div>
                    </div>
                  );
                })}
              </div>
            )}

            {/* TAB 3: PERFORMANCE ANALYTICS */}
            {activeTab === 'analytics' && (
              <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
                <div
                  className="rounded-2xl border p-6 space-y-4 shadow-xs"
                  style={{
                    backgroundColor: palette.cardBg,
                    borderColor: palette.border,
                  }}
                >
                  <h3 className="text-sm font-bold flex items-center gap-2" style={{ color: palette.text }}>
                    <BarChart3 className="w-4 h-4" style={{ color: palette.primary }} />
                    Category Allocation Breakdown
                  </h3>

                  <div className="space-y-3 text-xs">
                    {['Operations', 'Security & Infrastructure', 'Client Service', 'Database & API'].map((cat, idx) => {
                      const pct = [42, 28, 18, 12][idx];
                      return (
                        <div key={cat} className="space-y-1">
                          <div className="flex justify-between font-medium" style={{ color: palette.textMuted }}>
                            <span>{cat}</span>
                            <span className="font-mono">{pct}%</span>
                          </div>
                          <div className="w-full h-2 rounded-full overflow-hidden bg-black/20">
                            <div
                              className="h-full rounded-full transition-all duration-500"
                              style={{
                                width: `${pct}%`,
                                backgroundColor: palette.primary,
                              }}
                            />
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>

                <div
                  className="rounded-2xl border p-6 space-y-4 shadow-xs"
                  style={{
                    backgroundColor: palette.cardBg,
                    borderColor: palette.border,
                  }}
                >
                  <h3 className="text-sm font-bold flex items-center gap-2" style={{ color: palette.text }}>
                    <ShieldCheck className="w-4 h-4 text-emerald-400" />
                    System Health & Architectural Integrity
                  </h3>

                  <div className="grid grid-cols-2 gap-3 text-xs font-mono">
                    <div className="p-3 rounded-xl border bg-black/10" style={{ borderColor: palette.border }}>
                      <span className="opacity-70">Uptime SLA</span>
                      <p className="text-lg font-bold text-emerald-400 mt-1">99.98%</p>
                    </div>
                    <div className="p-3 rounded-xl border bg-black/10" style={{ borderColor: palette.border }}>
                      <span className="opacity-70">Average Latency</span>
                      <p className="text-lg font-bold text-indigo-400 mt-1">3.4 ms</p>
                    </div>
                    <div className="p-3 rounded-xl border bg-black/10" style={{ borderColor: palette.border }}>
                      <span className="opacity-70">Active Queries</span>
                      <p className="text-lg font-bold text-white mt-1">1,420 req/s</p>
                    </div>
                    <div className="p-3 rounded-xl border bg-black/10" style={{ borderColor: palette.border }}>
                      <span className="opacity-70">Security Audits</span>
                      <p className="text-lg font-bold text-emerald-400 mt-1">Passed (0 CVE)</p>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* TAB 4: ACTIVITY & OPERATIONS HISTORY */}
            {activeTab === 'audit' && (
              <div
                className="rounded-2xl border p-5 sm:p-6 space-y-5 shadow-xs"
                style={{
                  backgroundColor: palette.cardBg,
                  borderColor: palette.border,
                }}
              >
                {/* Header & Download Actions */}
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b pb-4" style={{ borderColor: palette.border }}>
                  <div>
                    <div className="flex items-center gap-2">
                      <History className="w-4 h-4 text-indigo-400" />
                      <h3 className="text-sm font-bold" style={{ color: palette.text }}>
                        Website Activity & Operations History
                      </h3>
                      <span
                        className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold"
                        style={{
                          backgroundColor: palette.badgeBg,
                          color: palette.badgeText,
                        }}
                      >
                        {history.length} Events Logged
                      </span>
                    </div>
                    <p className="text-[11px] mt-0.5 opacity-70" style={{ color: palette.textMuted }}>
                      Persistent chronological ledger tracking all records created, status advances, checkout orders, and data exports.
                    </p>
                  </div>

                  {/* Download History Action Buttons */}
                  <div className="flex flex-wrap items-center gap-2 shrink-0">
                    <button
                      type="button"
                      onClick={handleDownloadHistoryCSV}
                      title="Download Activity History as CSV"
                      className="px-3 py-1.5 rounded-xl border text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer hover:opacity-85 shadow-2xs"
                      style={{
                        backgroundColor: palette.buttonBg,
                        color: palette.buttonText,
                      }}
                    >
                      <Download className="w-3.5 h-3.5" />
                      <span>Download CSV</span>
                    </button>

                    <button
                      type="button"
                      onClick={handleDownloadHistoryJSON}
                      title="Download Activity History as JSON"
                      className="px-3 py-1.5 rounded-xl border text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer hover:opacity-85 shadow-2xs"
                      style={{
                        backgroundColor: palette.surface,
                        borderColor: palette.border,
                        color: palette.text,
                      }}
                    >
                      <Download className="w-3.5 h-3.5 text-indigo-400" />
                      <span>JSON</span>
                    </button>

                    <button
                      type="button"
                      onClick={handleDownloadHistoryReport}
                      title="Download Formatted Audit Log Report (.log)"
                      className="px-3 py-1.5 rounded-xl border text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer hover:opacity-85 shadow-2xs"
                      style={{
                        backgroundColor: palette.surface,
                        borderColor: palette.border,
                        color: palette.text,
                      }}
                    >
                      <FileText className="w-3.5 h-3.5 text-emerald-400" />
                      <span>Audit Report (.log)</span>
                    </button>

                    <button
                      type="button"
                      onClick={handleClearHistory}
                      title="Clear History Log"
                      className="p-1.5 rounded-xl border text-xs text-zinc-400 hover:text-red-400 hover:bg-red-500/10 transition-colors cursor-pointer"
                      style={{ borderColor: palette.border }}
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>

                {/* Search & Status Filter */}
                <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-3 text-xs">
                  <div className="relative flex-1 max-w-md">
                    <Search className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2 opacity-50" />
                    <input
                      type="text"
                      value={historySearch}
                      onChange={(e) => setHistorySearch(e.target.value)}
                      placeholder="Search history by action, actor, details, or category..."
                      className="w-full pl-9 pr-3 py-1.5 rounded-xl border bg-black/10 outline-none font-sans text-xs"
                      style={{ borderColor: palette.border }}
                    />
                  </div>

                  <div className="flex items-center space-x-1.5 overflow-x-auto">
                    {(['all', 'SUCCESS', 'INFO', 'WARNING'] as const).map((st) => (
                      <button
                        key={st}
                        onClick={() => setHistoryFilter(st)}
                        className="px-3 py-1 rounded-xl text-xs font-mono font-medium cursor-pointer transition-colors"
                        style={
                          historyFilter === st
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
                        {st === 'all' ? 'All Events' : st}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Event History Stream List */}
                <div className="space-y-2.5 max-h-[440px] overflow-y-auto pr-1">
                  {filteredHistory.map((evt) => {
                    const statusColor =
                      evt.status === 'SUCCESS'
                        ? 'text-emerald-400 border-emerald-500/30 bg-emerald-950/40'
                        : evt.status === 'WARNING'
                        ? 'text-amber-400 border-amber-500/30 bg-amber-950/40'
                        : 'text-indigo-400 border-indigo-500/30 bg-indigo-950/40';

                    return (
                      <div
                        key={evt.id}
                        className="p-3.5 rounded-xl border flex flex-col sm:flex-row sm:items-center justify-between gap-3 transition-colors hover:bg-black/5"
                        style={{
                          backgroundColor: palette.surface,
                          borderColor: palette.border,
                        }}
                      >
                        <div className="space-y-1 min-w-0 flex-1">
                          <div className="flex flex-wrap items-center gap-2">
                            <span className={`px-2 py-0.5 rounded text-[10px] font-mono font-bold border ${statusColor}`}>
                              {evt.status}
                            </span>
                            <span className="font-mono text-[10px] opacity-60">
                              {evt.id}
                            </span>
                            <span className="font-semibold text-xs" style={{ color: palette.text }}>
                              {evt.action}
                            </span>
                            <span
                              className="px-2 py-0.5 rounded-full text-[10px] font-mono border"
                              style={{
                                backgroundColor: palette.badgeBg,
                                color: palette.badgeText,
                                borderColor: palette.badgeBorder || palette.border,
                              }}
                            >
                              {evt.category}
                            </span>
                          </div>

                          <p className="text-xs leading-relaxed" style={{ color: palette.textMuted }}>
                            {evt.details}
                          </p>
                        </div>

                        <div className="flex sm:flex-col items-center sm:items-end justify-between text-[11px] font-mono shrink-0 opacity-75" style={{ color: palette.textMuted }}>
                          <span className="text-indigo-400 font-sans">{evt.actor}</span>
                          <span>{evt.timestamp}</span>
                        </div>
                      </div>
                    );
                  })}

                  {filteredHistory.length === 0 && (
                    <div className="text-center py-12 text-xs font-mono opacity-50">
                      No activity history found matching your query.
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        </div>

          {/* Floating Chrome-style "Customize Chrome" Pill when side panel is closed */}
          {!isThemePanelOpen && (
            <button
              type="button"
              onClick={() => setIsThemePanelOpen(true)}
              className="fixed sm:absolute bottom-5 right-5 z-20 inline-flex items-center gap-2 px-3.5 py-2 rounded-full bg-[#292A2D]/95 hover:bg-[#35363A] text-zinc-100 border border-white/15 shadow-xl text-xs font-medium backdrop-blur-md transition-all cursor-pointer"
            >
              <Palette className="w-3.5 h-3.5" style={{ color: palette.primary }} />
              <span>Customize Theme</span>
            </button>
          )}
        </div>

        {/* Chrome-style "Customize Chrome" Theme Side Panel */}
        {isThemePanelOpen && (
          <aside className="w-full sm:w-80 shrink-0 bg-[#292A2D] border-l border-[#3C4043] text-zinc-100 flex flex-col max-h-[780px] font-sans">
            <div className="px-4 py-3.5 border-b border-[#3C4043] flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Palette className="w-4 h-4 text-indigo-400" />
                <span className="text-sm font-semibold tracking-tight">Customize Chrome</span>
              </div>
              <button
                type="button"
                onClick={() => setIsThemePanelOpen(false)}
                className="p-1 rounded-full text-zinc-400 hover:text-white hover:bg-white/10 transition-colors cursor-pointer"
                title="Close Customize Panel"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Appearance Mode Filter */}
            <div className="px-4 pt-3.5 pb-2 space-y-2.5 border-b border-[#3C4043]/60">
              <span className="text-[11px] font-medium text-zinc-400 uppercase tracking-wider block">
                Appearance
              </span>
              <div className="grid grid-cols-3 gap-1 bg-[#202124] p-1 rounded-xl border border-[#3C4043]">
                <button
                  type="button"
                  onClick={() => setThemeModeFilter('all')}
                  className={`py-1.5 rounded-lg text-[11px] font-medium transition-colors cursor-pointer ${
                    themeModeFilter === 'all' ? 'bg-[#3C4043] text-white' : 'text-zinc-400 hover:text-white'
                  }`}
                >
                  All ({UI_THEMES.length})
                </button>
                <button
                  type="button"
                  onClick={() => setThemeModeFilter('dark')}
                  className={`py-1.5 rounded-lg text-[11px] font-medium transition-colors flex items-center justify-center gap-1 cursor-pointer ${
                    themeModeFilter === 'dark' ? 'bg-[#3C4043] text-white' : 'text-zinc-400 hover:text-white'
                  }`}
                >
                  <Moon className="w-3 h-3" />
                  <span>Dark</span>
                </button>
                <button
                  type="button"
                  onClick={() => setThemeModeFilter('light')}
                  className={`py-1.5 rounded-lg text-[11px] font-medium transition-colors flex items-center justify-center gap-1 cursor-pointer ${
                    themeModeFilter === 'light' ? 'bg-[#3C4043] text-white' : 'text-zinc-400 hover:text-white'
                  }`}
                >
                  <Sun className="w-3 h-3" />
                  <span>Light</span>
                </button>
              </div>
            </div>

            {/* Chrome-style Color Theme Swatch Grid */}
            <div className="flex-1 overflow-y-auto p-4 space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-[11px] font-medium text-zinc-400 uppercase tracking-wider">
                  Website Themes
                </span>
                <span className="text-[11px] text-zinc-400">{theme.name}</span>
              </div>

              <div className="grid grid-cols-2 gap-2.5">
                {UI_THEMES.filter((t) => themeModeFilter === 'all' || t.mode === themeModeFilter).map((t) => {
                  const isActive = t.id === theme.id;
                  return (
                    <button
                      key={t.id}
                      type="button"
                      onClick={() => {
                        if (onSelectTheme) {
                          onSelectTheme(t.id);
                          showToast('Theme Updated', `Applied "${t.name}" to your website.`);
                        }
                      }}
                      className={`group relative rounded-xl p-2.5 border text-left transition-all cursor-pointer flex flex-col items-center gap-2 ${
                        isActive
                          ? 'bg-[#35363A] border-indigo-400 ring-2 ring-indigo-500/30'
                          : 'bg-[#202124] border-[#3C4043] hover:border-zinc-500 hover:bg-[#2C2D31]'
                      }`}
                    >
                      {/* Chrome Split-Color Circle Swatch */}
                      <div className="relative w-12 h-12 rounded-full overflow-hidden border border-white/15 shadow-md">
                        <div
                          className="w-full h-1/2"
                          style={{ backgroundColor: t.palette.primary }}
                        />
                        <div className="w-full h-1/2 flex">
                          <div
                            className="w-1/2 h-full"
                            style={{ backgroundColor: t.palette.background }}
                          />
                          <div
                            className="w-1/2 h-full"
                            style={{ backgroundColor: t.palette.accent }}
                          />
                        </div>
                        {isActive && (
                          <div className="absolute inset-0 flex items-center justify-center bg-black/30">
                            <div className="w-5 h-5 rounded-full bg-indigo-500 text-white flex items-center justify-center shadow">
                              <Check className="w-3 h-3 stroke-[3]" />
                            </div>
                          </div>
                        )}
                      </div>

                      <div className="w-full text-center">
                        <div className="text-[11px] font-semibold text-zinc-100 truncate">
                          {t.name}
                        </div>
                        <div className="text-[10px] text-zinc-400 capitalize">
                          {t.mode} mode
                        </div>
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Footer Sync Status */}
            <div className="px-4 py-3 border-t border-[#3C4043] bg-[#202124] text-[11px] text-zinc-400 flex items-center justify-between">
              {isApplyingTheme ? (
                <span className="flex items-center gap-1.5 text-indigo-300">
                  <Loader2 className="w-3.5 h-3.5 animate-spin" />
                  Updating generated code...
                </span>
              ) : (
                <span className="flex items-center gap-1.5">
                  <span className="w-2 h-2 rounded-full bg-emerald-400" />
                  Live in Chrome preview
                </span>
              )}
              <span className="font-mono text-[10px] text-zinc-500">{theme.id}</span>
            </div>
          </aside>
        )}
      </div>

      {/* Slide-out Shopping Cart Drawer (for E-Commerce) */}
      {isCartOpen && domainInfo.type === 'ecommerce' && (
        <div className="fixed inset-0 z-50 flex justify-end bg-black/60 backdrop-blur-xs">
          <div
            className="w-full max-w-md h-full shadow-2xl p-6 flex flex-col justify-between border-l"
            style={{
              backgroundColor: palette.surface,
              borderColor: palette.border,
              color: palette.text,
            }}
          >
            <div className="space-y-4">
              <div className="flex items-center justify-between pb-3 border-b" style={{ borderColor: palette.border }}>
                <h3 className="text-base font-bold flex items-center gap-2">
                  <ShoppingCart className="w-4 h-4" />
                  Your Shopping Cart ({cart.reduce((s, i) => s + i.qty, 0)})
                </h3>
                <button
                  type="button"
                  onClick={() => setIsCartOpen(false)}
                  className="p-1 rounded-lg hover:bg-black/10 cursor-pointer"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>

              <div className="space-y-3 overflow-y-auto max-h-[420px]">
                {cart.map((item) => (
                  <div
                    key={item.id}
                    className="p-3 rounded-xl border flex items-center justify-between text-xs"
                    style={{
                      backgroundColor: palette.cardBg,
                      borderColor: palette.border,
                    }}
                  >
                    <div>
                      <p className="font-semibold line-clamp-1">{item.name}</p>
                      <p className="text-[11px]" style={{ color: palette.textMuted }}>
                        ${item.price.toFixed(2)} × {item.qty}
                      </p>
                    </div>
                    <div className="font-bold text-sm font-mono">
                      ${(item.price * item.qty).toFixed(2)}
                    </div>
                  </div>
                ))}

                {cart.length === 0 && (
                  <div className="text-center py-12 text-xs" style={{ color: palette.textMuted }}>
                    Your cart is currently empty.
                  </div>
                )}
              </div>
            </div>

            <div className="pt-4 border-t space-y-3" style={{ borderColor: palette.border }}>
              <div className="flex justify-between text-sm font-bold">
                <span>Subtotal</span>
                <span>${cartTotal.toFixed(2)}</span>
              </div>
              <button
                type="button"
                disabled={cart.length === 0}
                onClick={() => setIsCheckoutModalOpen(true)}
                className="w-full py-3 rounded-xl font-bold text-xs shadow-md transition-all cursor-pointer disabled:opacity-50"
                style={{
                  backgroundColor: palette.buttonBg,
                  color: palette.buttonText,
                }}
              >
                Proceed to Checkout
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Simulated Checkout Modal */}
      {isCheckoutModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-xs">
          <div
            className="w-full max-w-md rounded-2xl border p-6 space-y-5 shadow-2xl"
            style={{
              backgroundColor: palette.surface,
              borderColor: palette.border,
              color: palette.text,
            }}
          >
            <div className="flex justify-between items-center pb-2 border-b" style={{ borderColor: palette.border }}>
              <h3 className="text-base font-bold flex items-center gap-2">
                <CreditCard className="w-4 h-4 text-emerald-400" />
                Simulated Secure Checkout
              </h3>
              <button onClick={() => setIsCheckoutModalOpen(false)}>
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="space-y-3 text-xs">
              <div className="p-3 rounded-xl border bg-black/10 flex justify-between" style={{ borderColor: palette.border }}>
                <span>Order Total Amount:</span>
                <span className="font-bold font-mono">${cartTotal.toFixed(2)}</span>
              </div>
              <div>
                <label className="block mb-1 opacity-70">Full Name</label>
                <input
                  type="text"
                  defaultValue="Alex Mercer"
                  className="w-full p-2.5 rounded-xl border bg-black/10 outline-none text-xs"
                  style={{ borderColor: palette.border }}
                />
              </div>
              <div>
                <label className="block mb-1 opacity-70">Shipping Address</label>
                <input
                  type="text"
                  defaultValue="742 Evergreen Terrace, Springfield"
                  className="w-full p-2.5 rounded-xl border bg-black/10 outline-none text-xs"
                  style={{ borderColor: palette.border }}
                />
              </div>
            </div>

            <div className="flex justify-end gap-2 pt-2">
              <button
                type="button"
                onClick={() => setIsCheckoutModalOpen(false)}
                className="px-4 py-2 text-xs font-semibold rounded-xl"
              >
                Cancel
              </button>
              <button
                type="button"
                onClick={handleCompleteCheckout}
                className="px-5 py-2.5 rounded-xl text-xs font-bold shadow-md cursor-pointer"
                style={{
                  backgroundColor: palette.buttonBg,
                  color: palette.buttonText,
                }}
              >
                Place Order Now
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Add New Record Modal */}
      {isAddModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-xs">
          <div
            className="w-full max-w-md rounded-2xl border p-6 space-y-5 shadow-2xl"
            style={{
              backgroundColor: palette.surface,
              borderColor: palette.border,
              color: palette.text,
            }}
          >
            <div className="flex justify-between items-center pb-2 border-b" style={{ borderColor: palette.border }}>
              <h3 className="text-base font-bold flex items-center gap-2">
                <Plus className="w-4 h-4" style={{ color: palette.primary }} />
                {domainInfo.actionLabel}
              </h3>
              <button onClick={() => setIsAddModalOpen(false)}>
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleAddItem} className="space-y-4 text-xs">
              <div>
                <label className="block mb-1 opacity-70 font-medium">
                  {domainInfo.primaryEntity} Title / Name *
                </label>
                <input
                  type="text"
                  required
                  value={formName}
                  onChange={(e) => setFormName(e.target.value)}
                  placeholder={`e.g. New ${domainInfo.primaryEntity}`}
                  className="w-full p-2.5 rounded-xl border bg-black/10 outline-none"
                  style={{ borderColor: palette.border }}
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block mb-1 opacity-70 font-medium">Category</label>
                  <input
                    type="text"
                    value={formCategory}
                    onChange={(e) => setFormCategory(e.target.value)}
                    placeholder="Operations, Sales..."
                    className="w-full p-2.5 rounded-xl border bg-black/10 outline-none"
                    style={{ borderColor: palette.border }}
                  />
                </div>

                <div>
                  <label className="block mb-1 opacity-70 font-medium">
                    {domainInfo.type === 'ecommerce' ? 'Price ($)' : 'Metric / Value'}
                  </label>
                  <input
                    type="text"
                    value={formMetric}
                    onChange={(e) => setFormMetric(e.target.value)}
                    placeholder="e.g. 149.00 or 99.4%"
                    className="w-full p-2.5 rounded-xl border bg-black/10 outline-none"
                    style={{ borderColor: palette.border }}
                  />
                </div>
              </div>

              <div>
                <label className="block mb-1 opacity-70 font-medium">Priority Level</label>
                <select
                  value={formPriority}
                  onChange={(e) => setFormPriority(e.target.value as any)}
                  className="w-full p-2.5 rounded-xl border bg-black/10 outline-none"
                  style={{ borderColor: palette.border }}
                >
                  <option value="High">High Priority</option>
                  <option value="Medium">Medium Priority</option>
                  <option value="Low">Low Priority</option>
                </select>
              </div>

              <div className="flex justify-end gap-2 pt-3 border-t" style={{ borderColor: palette.border }}>
                <button
                  type="button"
                  onClick={() => setIsAddModalOpen(false)}
                  className="px-4 py-2 text-xs font-semibold rounded-xl"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-5 py-2.5 rounded-xl text-xs font-bold shadow-md cursor-pointer"
                  style={{
                    backgroundColor: palette.buttonBg,
                    color: palette.buttonText,
                  }}
                >
                  Create & Publish
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
      {/* Item Detail Inspection Modal */}
      {selectedItemDetail && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-xs">
          <div
            className="w-full max-w-md rounded-2xl border p-6 space-y-4 shadow-2xl"
            style={{
              backgroundColor: palette.surface,
              borderColor: palette.border,
              color: palette.text,
            }}
          >
            <div className="flex justify-between items-center pb-2 border-b" style={{ borderColor: palette.border }}>
              <h3 className="text-sm font-bold flex items-center gap-2">
                <Eye className="w-4 h-4" style={{ color: palette.primary }} />
                Entity Details • {selectedItemDetail.id}
              </h3>
              <button onClick={() => setSelectedItemDetail(null)}>
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="space-y-3 text-xs">
              <div>
                <span className="opacity-60 text-[11px] block">Title / Entity Name</span>
                <p className="font-semibold text-sm mt-0.5">{selectedItemDetail.name}</p>
              </div>

              <div className="grid grid-cols-2 gap-3 pt-2 border-t" style={{ borderColor: palette.border }}>
                <div>
                  <span className="opacity-60 text-[11px] block">Category</span>
                  <p className="font-mono mt-0.5">{selectedItemDetail.category || 'General'}</p>
                </div>
                <div>
                  <span className="opacity-60 text-[11px] block">Status</span>
                  <span
                    className="inline-block mt-0.5 px-2 py-0.5 rounded text-[10px] font-bold font-mono"
                    style={{
                      backgroundColor: palette.badgeBg,
                      color: palette.badgeText,
                    }}
                  >
                    {selectedItemDetail.status}
                  </span>
                </div>
              </div>

              {selectedItemDetail.metric && (
                <div className="pt-2 border-t" style={{ borderColor: palette.border }}>
                  <span className="opacity-60 text-[11px] block">Recorded Metric / SLA</span>
                  <p className="font-mono mt-0.5">{selectedItemDetail.metric}</p>
                </div>
              )}
            </div>

            <div className="flex justify-end pt-3 border-t" style={{ borderColor: palette.border }}>
              <button
                type="button"
                onClick={() => setSelectedItemDetail(null)}
                className="px-4 py-2 text-xs font-semibold rounded-xl bg-black/20 hover:bg-black/30"
              >
                Close
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
