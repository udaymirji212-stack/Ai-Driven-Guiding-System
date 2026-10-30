import React from 'react';
import { useParams, useNavigate, useOutletContext } from 'react-router-dom';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import { projectApi } from '../services/projectApi';
import { workflowApi } from '../services/workflowApi';
import type { Project } from '../types/project';
import { WorkspaceStage } from '../components/workflow/WorkspaceStage';

export const WorkspacePage: React.FC = () => {
  const { projectId } = useParams<{ projectId: string }>();
  const { project: outletProject } = useOutletContext<{ project?: Project }>() || {};
  const navigate = useNavigate();
  const queryClient = useQueryClient();

  const { data: project = outletProject, refetch } = useQuery({
    queryKey: ['project', projectId],
    queryFn: () => projectApi.getById(projectId!),
    initialData: outletProject,
    enabled: !!projectId,
  });

  const handleAdvance = async () => {
    if (!projectId) return;
    await workflowApi.runReview(projectId);
    await workflowApi.runTests(projectId);
    navigate(`/projects/${projectId}/review-testing`);
  };

  const handleRefresh = () => {
    refetch();
    queryClient.invalidateQueries({ queryKey: ['project', projectId] });
    queryClient.invalidateQueries({ queryKey: ['workspace-files', projectId] });
    queryClient.invalidateQueries({ queryKey: ['workspace-tree', projectId] });
  };

  if (!project) {
    return (
      <div className="flex flex-col items-center justify-center p-16 font-sans">
        <div className="w-10 h-10 border-4 border-zinc-200 border-t-indigo-600 rounded-full animate-spin mb-4" />
        <p className="text-xs text-zinc-500 font-mono">Loading Workspace & Live Preview...</p>
      </div>
    );
  }

  return (
    <WorkspaceStage
      project={project}
      onAdvance={handleAdvance}
      onRefreshProject={handleRefresh}
    />
  );
};
