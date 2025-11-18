import React, { useState, useCallback, useRef } from 'react';
import ReactFlow, {
  ReactFlowProvider,
  addEdge,
  useNodesState,
  useEdgesState,
  Controls,
  Background,
  MiniMap,
} from 'reactflow';
import 'reactflow/dist/style.css';
import './PipelineEditor.css';
import ComponentNode from './ComponentNode';

const nodeTypes = {
  sklearnComponent: ComponentNode,
};

let nodeId = 0;
const getId = () => `node_${nodeId++}`;

const PipelineEditor = ({ onGenerate }) => {
  const reactFlowWrapper = useRef(null);
  const [nodes, setNodes, onNodesChange] = useNodesState([]);
  const [edges, setEdges, onEdgesChange] = useEdgesState([]);
  const [reactFlowInstance, setReactFlowInstance] = useState(null);
  const [selectedNode, setSelectedNode] = useState(null);

  const onConnect = useCallback(
    (params) => setEdges((eds) => addEdge({ ...params, animated: true, type: 'smoothstep' }, eds)),
    [setEdges]
  );

  const onDragOver = useCallback((event) => {
    event.preventDefault();
    event.dataTransfer.dropEffect = 'move';
  }, []);

  const onDrop = useCallback(
    (event) => {
      event.preventDefault();

      const reactFlowBounds = reactFlowWrapper.current.getBoundingClientRect();
      const componentData = JSON.parse(event.dataTransfer.getData('application/reactflow'));

      if (!componentData || !reactFlowInstance) {
        return;
      }

      const position = reactFlowInstance.project({
        x: event.clientX - reactFlowBounds.left,
        y: event.clientY - reactFlowBounds.top,
      });

      // Initialize parameters with default values
      const initialParameters = {};
      if (componentData.parameters) {
        Object.entries(componentData.parameters).forEach(([key, config]) => {
          initialParameters[key] = config.default;
        });
      }

      const newNode = {
        id: getId(),
        type: componentData.type,
        position,
        data: {
          ...componentData,
          parameters: initialParameters,
          onConfigChange: (nodeId, newConfig) => {
            setNodes((nds) =>
              nds.map((node) =>
                node.id === nodeId
                  ? { ...node, data: { ...node.data, parameters: newConfig } }
                  : node
              )
            );
          }
        },
      };

      setNodes((nds) => nds.concat(newNode));
    },
    [reactFlowInstance, setNodes]
  );

  const onNodeClick = useCallback((event, node) => {
    setSelectedNode(node);
  }, []);

  const onPaneClick = useCallback(() => {
    setSelectedNode(null);
  }, []);

  const handleGenerate = useCallback(() => {
    if (nodes.length === 0) {
      alert('Please add at least one component to the pipeline');
      return;
    }

    onGenerate(nodes, edges);
  }, [nodes, edges, onGenerate]);

  const handleClear = useCallback(() => {
    if (window.confirm('Are you sure you want to clear the pipeline?')) {
      setNodes([]);
      setEdges([]);
      setSelectedNode(null);
    }
  }, [setNodes, setEdges]);

  const handleDeleteNode = useCallback(() => {
    if (selectedNode) {
      setNodes((nds) => nds.filter((node) => node.id !== selectedNode.id));
      setEdges((eds) => eds.filter((edge) =>
        edge.source !== selectedNode.id && edge.target !== selectedNode.id
      ));
      setSelectedNode(null);
    }
  }, [selectedNode, setNodes, setEdges]);

  return (
    <div className="pipeline-editor">
      <div className="pipeline-toolbar">
        <button onClick={handleGenerate} className="btn btn-primary">
          🚀 Build Pipeline
        </button>
        <button onClick={handleClear} className="btn btn-secondary">
          🗑️ Clear
        </button>
        {selectedNode && (
          <button onClick={handleDeleteNode} className="btn btn-danger">
            ❌ Delete Selected
          </button>
        )}
        <div className="node-count">
          {nodes.length} component{nodes.length !== 1 ? 's' : ''}
        </div>
      </div>

      <div className="reactflow-wrapper" ref={reactFlowWrapper}>
        <ReactFlowProvider>
          <ReactFlow
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onConnect={onConnect}
            onInit={setReactFlowInstance}
            onDrop={onDrop}
            onDragOver={onDragOver}
            onNodeClick={onNodeClick}
            onPaneClick={onPaneClick}
            nodeTypes={nodeTypes}
            fitView
            snapToGrid
            snapGrid={[15, 15]}
          >
            <Background color="#aaa" gap={16} />
            <Controls />
            <MiniMap
              nodeColor={(node) => {
                if (node.data.category === 'estimators') return '#f87171';
                if (node.data.category === 'preprocessing') return '#60a5fa';
                if (node.data.category === 'feature_selection') return '#34d399';
                if (node.data.category === 'decomposition') return '#fbbf24';
                return '#a78bfa';
              }}
              nodeStrokeWidth={3}
              zoomable
              pannable
            />
          </ReactFlow>
        </ReactFlowProvider>
      </div>

      {nodes.length === 0 && (
        <div className="empty-state">
          <div className="empty-state-content">
            <h3>👋 Get Started!</h3>
            <p>Drag components from the left panel to build your sklearn pipeline</p>
            <ul>
              <li>📦 Add preprocessing, transformers, and estimators</li>
              <li>🔗 Connect them in sequence</li>
              <li>⚙️ Configure parameters by clicking on components</li>
              <li>🚀 Click "Build Pipeline" to generate code</li>
            </ul>
          </div>
        </div>
      )}
    </div>
  );
};

export default PipelineEditor;
