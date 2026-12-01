import React, { useState } from 'react';
import { Outlet, useParams, Link } from 'react-router-dom';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import { projectApi } from '../../services/projectApi';
import { exportApi } from '../../services/exportApi';
import { WorkflowStepper } from './WorkflowStepper';
import { Button } from '../common/Button';
import { Badge } from '../common/Badge';
import { Modal } from '../common/Modal';
import {
  Download,
  ArrowLeft,
  History,
  FileText,
  CheckCircle2,
  Search,
  Sparkles,
  ShieldCheck,
  Activity,
  Trash2,
} from 'lucide-react';
import confetti from 'canvas-confetti';
import { getThemeById } from '../../constants/themes';

interface HistoryEvent {
  id: string;
  timestamp: string;
  action: string;
  category: string;
  actor: string;
  details: string;
  status: 'SUCCESS' | 'INFO' | 'WARNING';
}

export const ProjectLayout: React.FC = () => {
  const { projectId } = useParams<{ projectId: string }>();
  const queryClient = useQueryClient();
  const [isExporting, setIsExporting] = useState(false);
  const [isHistoryModalOpen, setIsHistoryModalOpen] = useState(false);
  const [historyTab, setHistoryTab] = useState<'website' | 'milestones'>('website');
  const [historySearch, setHistorySearch] = useState('');

  const { data: project, isLoading, error } = useQuery({
    queryKey: ['project', projectId],
    queryFn: () => projectApi.getById(projectId!),
    enabled: !!projectId,
  });

  const getWebsiteHistory = (): HistoryEvent[] => {
    if (!project) return [];
    try {
      const stored = localStorage.getItem(`bm_site_history_${project.id}`);
      if (stored) {
        return JSON.parse(stored);
      }
    } catch (e) {
      console.error('Failed to load website history:', e);
    }
    return [];
  };

  const handleExportZip = async () => {
    if (!project) return;
    try {
      setIsExporting(true);
      await exportApi.downloadZip(project.id, project.name);
      confetti({
        particleCount: 80,
        spread: 70,
        origin: { y: 0.6 },
        colors: ['#6366F1', '#4F46E5', '#A5B4FC'],
      });
      queryClient.invalidateQueries({ queryKey: ['project', projectId] });
    } catch (err: any) {
      alert(err.message || 'Failed to download ZIP');
    } finally {
      setIsExporting(false);
    }
  };

  const downloadHistoryCSV = () => {
    if (!project) return;
    const siteHistory = getWebsiteHistory();
    const rows = [
      ['Event ID', 'Timestamp', 'Action', 'Category', 'Actor', 'Status', 'Details'],
      ...siteHistory.map((e) => [
        `"${e.id}"`,
        `"${e.timestamp}"`,
        `"${e.action.replace(/"/g, '""')}"`,
        `"${e.category}"`,
        `"${e.actor}"`,
        `"${e.status}"`,
        `"${e.details.replace(/"/g, '""')}"`,
      ]),
    ];
    const csvContent = 'data:text/csv;charset=utf-8,' + rows.map((r) => r.join(',')).join('\n');
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', `${project.name.toLowerCase().replace(/[^a-z0-9]/g, '_')}_history.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const downloadHistoryJSON = () => {
    if (!project) return;
    const siteHistory = getWebsiteHistory();
    const payload = {
      project_id: project.id,
      project_name: project.name,
      domain: (project.metadata_info?.domain as string) || 'Interactive Web Application',
      current_stage: project.current_stage,
      status: project.status,
      exported_at: new Date().toISOString(),
      total_events: siteHistory.length,
      history: siteHistory,
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${project.name.toLowerCase().replace(/[^a-z0-9]/g, '_')}_history.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  };

  const downloadAuditReport = () => {
    if (!project) return;
    const siteHistory = getWebsiteHistory();
    const cleanDate = new Date().toLocaleString();
    let report = `================================================================================\n`;
    report += `BUILDMIND ENTERPRISE PLATFORM - WEBSITE ACTIVITY & AUDIT REPORT\n`;
    report += `================================================================================\n`;
    report += `Project Name    : ${project.name}\n`;
    report += `Project ID      : ${project.id}\n`;
    report += `Domain Type     : ${(project.metadata_info?.domain as string) || 'Interactive Web Application'}\n`;
    report += `Tech Stack      : ${project.preferred_tech_stack}\n`;
    report += `Current Stage   : ${project.current_stage}\n`;
    report += `Exported On     : ${cleanDate}\n`;
    report += `Total Events    : ${siteHistory.length}\n`;
    report += `================================================================================\n\n`;

    report += `--- CHRONOLOGICAL EVENT LEDGER ---\n\n`;
    if (siteHistory.length === 0) {
      report += `No interactive website events recorded yet.\n`;
    } else {
      siteHistory.forEach((e, idx) => {
        report += `[${idx + 1}] ${e.timestamp} | ${e.status} | ${e.category.toUpperCase()}\n`;
        report += `    Action : ${e.action}\n`;
        report += `    Actor  : ${e.actor}\n`;
        report += `    Details: ${e.details}\n`;
        report += `--------------------------------------------------------------------------------\n`;
      });
    }

    const blob = new Blob([report], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${project.name.toLowerCase().replace(/[^a-z0-9]/g, '_')}_audit_report.log`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  };

  const clearHistory = () => {
    if (!project) return;
    if (window.confirm('Are you sure you want to clear the website activity history?')) {
      localStorage.removeItem(`bm_site_history_${project.id}`);
      queryClient.invalidateQueries({ queryKey: ['project', projectId] });
      setIsHistoryModalOpen(false);
    }
  };

  if (isLoading) {
    return (
      <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20 py-16 text-center">
        <div className="w-10 h-10 border-4 border-zinc-200 border-t-indigo-600 rounded-full animate-spin mx-auto mb-4" />
        <p className="font-sans text-sm text-zinc-500">Loading Project Workspace...</p>
      </div>
    );
  }

  if (error || !project) {
    return (
      <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20 py-16 text-center">
        <h2 className="font-serif text-2xl text-rose-800">Project Not Found</h2>
        <p className="text-sm text-zinc-500 mt-2 mb-6">
          The requested project does not exist or you do not have permission to view it.
        </p>
        <Link to="/dashboard">
          <Button variant="primary">Return to Dashboard</Button>
        </Link>
      </div>
    );
  }

  const websiteEvents = getWebsiteHistory();
  const filteredEvents = websiteEvents.filter((e) => {
    if (!historySearch) return true;
    const term = historySearch.toLowerCase();
    return (
      e.action.toLowerCase().includes(term) ||
      e.category.toLowerCase().includes(term) ||
      e.details.toLowerCase().includes(term) ||
      e.actor.toLowerCase().includes(term)
    );
  });

  const stageOrder = [
    'requirements',
    'srs',
    'architecture',
    'database_api',
    'code_generation',
    'workspace',
    'review_testing',
    'documentation',
    'export',
    'completed',
  ];
  const currentStageIndex = stageOrder.indexOf(project.current_stage);

  const milestones = [
    {
      title: 'Project Inception & Requirements',
      stage: 'requirements',
      desc: 'Business requirements formulated and user stories synthesized.',
      done: currentStageIndex >= 0,
    },
    {
      title: 'Software Specifications (SRS)',
      stage: 'srs',
      desc: 'IEEE 830-compliant functional requirements and edge cases generated.',
      done: currentStageIndex >= 1,
    },
    {
      title: 'System Architecture Blueprint',
      stage: 'architecture',
      desc: 'Flow diagrams, component topology, and data flows synthesized.',
      done: currentStageIndex >= 2,
    },
    {
      title: 'Database Schema & REST API Contract',
      stage: 'database_api',
      desc: 'PostgreSQL relational tables, indexes, and OpenAPI 3.1 endpoints designed.',
      done: currentStageIndex >= 3,
    },
    {
      title: 'Code Generation Engine',
      stage: 'code_generation',
      desc: 'Fullstack application components, backend services, and domain templates synthesized.',
      done: currentStageIndex >= 4,
    },
    {
      title: 'Live Workspace & Interactive Sandbox',
      stage: 'workspace',
      desc: 'Real-time multi-device simulation with persistent data operations.',
      done: currentStageIndex >= 5,
    },
    {
      title: 'Code Quality & Test Verification',
      stage: 'review_testing',
      desc: 'Automated test suites, linter checks, and security compliance validated.',
      done: currentStageIndex >= 6,
    },
    {
      title: 'Documentation & API Guides',
      stage: 'documentation',
      desc: 'Interactive developer guides, deployment runbooks, and architectural diagrams.',
      done: currentStageIndex >= 7,
    },
    {
      title: 'Production Export & Deployment',
      stage: 'export',
      desc: 'Sanitized ZIP distribution archive with Docker containers and CI/CD pipelines.',
      done: currentStageIndex >= 8 || project.status === 'completed',
    },
  ];

  return (
    <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20 py-8 space-y-6 font-sans">
      {/* Top Banner & Actions */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-zinc-200/80 pb-6">
        <div>
          <div className="flex items-center gap-2 mb-1.5">
            <Link
              to="/dashboard"
              className="text-xs font-sans text-zinc-500 hover:text-zinc-900 inline-flex items-center gap-1 transition-colors"
            >
              <ArrowLeft className="w-3.5 h-3.5" /> Dashboard
            </Link>
            <span className="text-xs text-zinc-300">/</span>
            <Badge variant="lime" size="sm">
              {project.preferred_tech_stack}
            </Badge>
            {(() => {
              const theme = getThemeById(project.ui_theme);
              return (
                <div
                  className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-mono font-medium border shadow-2xs"
                  style={{
                    backgroundColor: theme.palette.badgeBg,
                    color: theme.palette.badgeText,
                    borderColor: theme.palette.border,
                  }}
                  title={`Visual Theme: ${theme.name}`}
                >
                  <span
                    className="w-2 h-2 rounded-full shrink-0"
                    style={{ backgroundColor: theme.palette.primary }}
                  />
                  <span>Theme: {theme.name}</span>
                </div>
              );
            })()}
            {project.status === 'completed' && (
              <Badge variant="success" size="sm">
                Production Ready
              </Badge>
            )}
          </div>
          <h1 className="text-3xl sm:text-4xl font-serif text-zinc-900">
            {project.name}
          </h1>
          <p className="text-sm text-zinc-500 mt-1 max-w-3xl line-clamp-1">
            {project.business_idea}
          </p>
        </div>

        <div className="flex items-center gap-2.5 shrink-0">
          {/* Project History Button */}
          <Button
            variant="outline"
            size="md"
            icon={<History className="w-4 h-4 text-indigo-600" />}
            onClick={() => setIsHistoryModalOpen(true)}
            title="View website activity history, timeline milestones, and download CSV/JSON logs"
          >
            Website History ({websiteEvents.length})
          </Button>

          <Button
            variant="accent"
            size="md"
            icon={<Download className="w-4 h-4" />}
            isLoading={isExporting}
            onClick={handleExportZip}
            title="Download complete sanitized project ZIP archive"
          >
            Export ZIP Archive
          </Button>
        </div>
      </div>

      {/* Step Progression Bar */}
      <WorkflowStepper currentStage={project.current_stage} />

      {/* Stage Workspace Content */}
      <div className="pt-2">
        <Outlet context={{ project }} />
      </div>

      {/* Project & Website History Modal */}
      <Modal
        isOpen={isHistoryModalOpen}
        onClose={() => setIsHistoryModalOpen(false)}
        title="Website Activity & Project History"
        description={`Persistent chronological history log and milestone tracking for ${project.name}`}
        maxWidth="4xl"
      >
        <div className="space-y-5">
          {/* Header Stats & Download Actions */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-4 rounded-xl bg-zinc-50 border border-zinc-200">
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 text-xs">
              <div>
                <span className="text-zinc-400 block font-mono text-[10px] uppercase">Total Events</span>
                <span className="font-bold text-zinc-900 text-sm font-mono">{websiteEvents.length} Recorded</span>
              </div>
              <div>
                <span className="text-zinc-400 block font-mono text-[10px] uppercase">Domain Model</span>
                <span className="font-bold text-zinc-900 text-sm capitalize">{(project.metadata_info?.domain as string) || 'Interactive Web App'}</span>
              </div>
              <div>
                <span className="text-zinc-400 block font-mono text-[10px] uppercase">Current Stage</span>
                <span className="font-bold text-indigo-600 text-sm uppercase">{project.current_stage}</span>
              </div>
              <div>
                <span className="text-zinc-400 block font-mono text-[10px] uppercase">Tech Stack</span>
                <span className="font-bold text-zinc-900 text-sm">{project.preferred_tech_stack.split('+')[0]}</span>
              </div>
            </div>

            {/* Download Buttons */}
            <div className="flex items-center gap-2 shrink-0">
              <Button
                variant="primary"
                size="sm"
                icon={<Download className="w-3.5 h-3.5" />}
                onClick={downloadHistoryCSV}
                title="Download history log as CSV spreadsheet"
              >
                Download CSV
              </Button>
              <Button
                variant="outline"
                size="sm"
                icon={<Download className="w-3.5 h-3.5 text-indigo-600" />}
                onClick={downloadHistoryJSON}
                title="Download history log as structured JSON"
              >
                JSON
              </Button>
              <Button
                variant="outline"
                size="sm"
                icon={<FileText className="w-3.5 h-3.5 text-emerald-600" />}
                onClick={downloadAuditReport}
                title="Download audit report as formatted .log"
              >
                Audit Log
              </Button>
              {websiteEvents.length > 0 && (
                <button
                  type="button"
                  onClick={clearHistory}
                  title="Clear recorded website history"
                  className="p-1.5 rounded-lg border border-zinc-200 text-zinc-400 hover:text-rose-600 hover:bg-rose-50 transition-colors cursor-pointer"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
          </div>

          {/* Modal Tab Controls */}
          <div className="flex items-center border-b border-zinc-200 space-x-1">
            <button
              onClick={() => setHistoryTab('website')}
              className={`flex items-center gap-2 px-4 py-2 text-xs font-semibold border-b-2 transition-colors cursor-pointer ${
                historyTab === 'website'
                  ? 'border-indigo-600 text-indigo-600'
                  : 'border-transparent text-zinc-500 hover:text-zinc-900'
              }`}
            >
              <Activity className="w-3.5 h-3.5" />
              <span>Interactive Website Activity ({websiteEvents.length})</span>
            </button>
            <button
              onClick={() => setHistoryTab('milestones')}
              className={`flex items-center gap-2 px-4 py-2 text-xs font-semibold border-b-2 transition-colors cursor-pointer ${
                historyTab === 'milestones'
                  ? 'border-indigo-600 text-indigo-600'
                  : 'border-transparent text-zinc-500 hover:text-zinc-900'
              }`}
            >
              <ShieldCheck className="w-3.5 h-3.5" />
              <span>SDLC Platform Milestones</span>
            </button>
          </div>

          {/* TAB 1: Interactive Website Activity Log */}
          {historyTab === 'website' && (
            <div className="space-y-3">
              <div className="relative">
                <Search className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2 text-zinc-400" />
                <input
                  type="text"
                  value={historySearch}
                  onChange={(e) => setHistorySearch(e.target.value)}
                  placeholder="Filter events by action, category, actor, or details..."
                  className="w-full pl-9 pr-3 py-1.5 text-xs rounded-lg border border-zinc-200 bg-white focus:outline-none focus:border-indigo-500"
                />
              </div>

              <div className="max-h-80 overflow-y-auto space-y-2 pr-1">
                {filteredEvents.length === 0 ? (
                  <div className="text-center py-10 px-4 rounded-xl border border-dashed border-zinc-200 bg-zinc-50">
                    <History className="w-8 h-8 text-zinc-300 mx-auto mb-2" />
                    <p className="text-sm font-semibold text-zinc-700">No Website Events Recorded Yet</p>
                    <p className="text-xs text-zinc-500 mt-1 max-w-sm mx-auto">
                      Navigate to the Workspace stage to interact with your live website (create records, advance status, or add to cart). Every action will appear in this history log.
                    </p>
                    <div className="mt-4">
                      <Link
                        to={`/projects/${project.id}/workspace`}
                        onClick={() => setIsHistoryModalOpen(false)}
                      >
                        <Button variant="outline" size="sm" icon={<Sparkles className="w-3.5 h-3.5" />}>
                          Launch Live Website Sandbox
                        </Button>
                      </Link>
                    </div>
                  </div>
                ) : (
                  filteredEvents.map((event) => (
                    <div
                      key={event.id}
                      className="p-3 rounded-lg border border-zinc-200 bg-white hover:border-indigo-200 transition-colors text-xs flex flex-col sm:flex-row sm:items-center justify-between gap-2 shadow-2xs"
                    >
                      <div className="space-y-0.5">
                        <div className="flex items-center gap-2">
                          <span
                            className={`px-1.5 py-0.5 rounded text-[10px] font-mono font-bold uppercase ${
                              event.status === 'SUCCESS'
                                ? 'bg-emerald-100 text-emerald-800'
                                : event.status === 'WARNING'
                                ? 'bg-amber-100 text-amber-800'
                                : 'bg-indigo-100 text-indigo-800'
                            }`}
                          >
                            {event.category}
                          </span>
                          <span className="font-semibold text-zinc-900">{event.action}</span>
                          <span className="text-zinc-400 text-[10px]">by {event.actor}</span>
                        </div>
                        <p className="text-zinc-600 font-sans text-xs">{event.details}</p>
                      </div>

                      <div className="text-right shrink-0">
                        <span className="text-[11px] font-mono text-zinc-400 block">{event.timestamp}</span>
                        <span className="text-[10px] text-zinc-400 font-mono">ID: {event.id}</span>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>
          )}

          {/* TAB 2: SDLC Platform Milestones */}
          {historyTab === 'milestones' && (
            <div className="space-y-2 max-h-80 overflow-y-auto pr-1">
              {milestones.map((m, idx) => (
                <div
                  key={m.stage}
                  className={`p-3 rounded-lg border text-xs flex items-center justify-between gap-3 ${
                    m.done
                      ? 'bg-emerald-50/50 border-emerald-200'
                      : 'bg-zinc-50 border-zinc-200 opacity-60'
                  }`}
                >
                  <div className="flex items-center gap-3">
                    <div
                      className={`w-7 h-7 rounded-full flex items-center justify-center shrink-0 text-xs font-bold ${
                        m.done
                          ? 'bg-emerald-600 text-white'
                          : 'bg-zinc-200 text-zinc-500'
                      }`}
                    >
                      {m.done ? <CheckCircle2 className="w-4 h-4" /> : idx + 1}
                    </div>
                    <div>
                      <div className="font-semibold text-zinc-900 flex items-center gap-2">
                        <span>{m.title}</span>
                        {m.done ? (
                          <span className="text-[10px] font-mono text-emerald-700 bg-emerald-100 px-1.5 py-0.2 rounded font-bold">
                            COMPLETED
                          </span>
                        ) : (
                          <span className="text-[10px] font-mono text-zinc-500 bg-zinc-200 px-1.5 py-0.2 rounded font-bold">
                            PENDING
                          </span>
                        )}
                      </div>
                      <p className="text-zinc-500 text-[11px] mt-0.5">{m.desc}</p>
                    </div>
                  </div>

                  <span className="text-[10px] font-mono uppercase text-zinc-400">
                    STAGE: {m.stage}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </Modal>
    </div>
  );
};

