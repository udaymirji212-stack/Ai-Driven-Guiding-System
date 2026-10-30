import React, { useCallback, useEffect, useMemo } from 'react';
import {
  ReactFlow,
  MiniMap,
  Controls,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
  BackgroundVariant,
  type Connection,
  type Edge,
  type Node,
} from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import { CustomNode } from './CustomNode';
import { getThemeById } from '../../constants/themes';

const nodeTypes = {
  customNode: CustomNode,
};

interface ArchitectureFlowProps {
  initialNodes: Node[];
  initialEdges: Edge[];
  themeId?: string;
}

export const ArchitectureFlow: React.FC<ArchitectureFlowProps> = ({
  initialNodes,
  initialEdges,
  themeId = 'obsidian-dark',
}) => {
  const activeTheme = getThemeById(themeId);

  // Augment nodes with theme data so CustomNode styles according to selected theme
  const themedNodes = useMemo(() => {
    return (initialNodes || []).map((node) => ({
      ...node,
      data: {
        ...node.data,
        themeId: activeTheme.id,
        themeMode: activeTheme.mode,
        palette: activeTheme.palette,
      },
    }));
  }, [initialNodes, activeTheme]);

  const themedEdges = useMemo(() => {
    return (initialEdges || []).map((e) => ({
      ...e,
      style: { stroke: activeTheme.palette.primary, strokeWidth: 2 },
    }));
  }, [initialEdges, activeTheme]);

  const [nodes, setNodes, onNodesChange] = useNodesState(themedNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(themedEdges);

  // Sync state if initialNodes/initialEdges prop updates upon regeneration or theme change
  useEffect(() => {
    setNodes(themedNodes);
    setEdges(themedEdges);
  }, [themedNodes, themedEdges, setNodes, setEdges]);

  const onConnect = useCallback(
    (params: Connection) =>
      setEdges((eds) =>
        addEdge(
          {
            ...params,
            animated: true,
            style: { stroke: activeTheme.palette.primary, strokeWidth: 2 },
          },
          eds
        )
      ),
    [setEdges, activeTheme.palette.primary]
  );

  return (
    <div
      className="w-full h-[600px] rounded-3xl border overflow-hidden shadow-xl relative transition-all duration-300"
      style={{
        backgroundColor: activeTheme.palette.background,
        borderColor: activeTheme.palette.border,
      }}
    >
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
        nodeTypes={nodeTypes}
        fitView
        fitViewOptions={{ padding: 0.2, maxZoom: 1.1, minZoom: 0.5 }}
        attributionPosition="bottom-right"
      >
        <Controls
          className="!rounded-2xl overflow-hidden shadow-md"
          style={{
            backgroundColor: activeTheme.palette.surface,
            borderColor: activeTheme.palette.border,
          }}
        />
        <MiniMap
          className="!rounded-2xl overflow-hidden shadow-md"
          style={{
            backgroundColor: activeTheme.palette.surface,
            borderColor: activeTheme.palette.border,
          }}
          nodeColor={(n) => {
            const cat = n.data?.category;
            if (cat === 'Frontend') return activeTheme.palette.primary;
            if (cat === 'Gateway') return activeTheme.palette.secondary;
            if (cat === 'Backend') return activeTheme.palette.accent;
            if (cat === 'Database') return '#EC4899';
            if (cat === 'AI Service') return '#38BDF8';
            if (cat === 'Worker') return '#F59E0B';
            if (cat === 'Cache') return '#F43F5E';
            if (cat === 'Storage') return '#A855F7';
            if (cat === 'Security' || cat === 'Auth') return '#14B8A6';
            if (cat === 'Media Service') return '#3B82F6';
            if (cat === 'Deployment') return '#64748B';
            return activeTheme.palette.primary;
          }}
        />
        <Background
          variant={BackgroundVariant.Dots}
          gap={18}
          size={1.2}
          color={activeTheme.palette.primary}
          className="opacity-20"
        />
      </ReactFlow>
    </div>
  );
};
