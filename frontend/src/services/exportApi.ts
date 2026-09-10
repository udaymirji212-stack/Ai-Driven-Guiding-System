import { apiClient } from './api';

export interface VSCodeOpenResponse {
  status: string;
  project_name: string;
  local_path: string;
  vscode_uri: string;
  vscode_launched: boolean;
  run_command: string;
  message: string;
}

export const exportApi = {
  downloadZip: (projectId: string, projectName: string) => {
    const filename = `${projectName.toLowerCase().replace(/\s+/g, '_')}_source.zip`;
    return apiClient.download(`/projects/${projectId}/export/zip`, filename);
  },

  openInVSCode: (projectId: string): Promise<VSCodeOpenResponse> => {
    return apiClient.post(`/projects/${projectId}/export/open-vscode`);
  },
};

