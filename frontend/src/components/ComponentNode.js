import React, { memo, useState } from 'react';
import { Handle, Position } from 'reactflow';
import './ComponentNode.css';
import ParameterConfig from './ParameterConfig';

const ComponentNode = ({ data, id, selected }) => {
  const [showConfig, setShowConfig] = useState(false);

  const getCategoryColor = (category) => {
    const colors = {
      preprocessing: '#3b82f6',
      feature_selection: '#10b981',
      decomposition: '#f59e0b',
      estimators: '#ef4444',
      imputation: '#8b5cf6'
    };
    return colors[category] || '#6366f1';
  };

  const handleConfigChange = (newParams) => {
    if (data.onConfigChange) {
      data.onConfigChange(id, newParams);
    }
    setShowConfig(false);
  };

  const isEstimator = data.category === 'estimators';

  return (
    <>
      <div
        className={`component-node ${selected ? 'selected' : ''}`}
        style={{ borderColor: getCategoryColor(data.category) }}
      >
        {!isEstimator && (
          <Handle
            type="target"
            position={Position.Top}
            className="node-handle"
          />
        )}

        <div className="node-header" style={{ backgroundColor: getCategoryColor(data.category) }}>
          <div className="node-title">{data.label}</div>
          <button
            className="config-button"
            onClick={() => setShowConfig(!showConfig)}
            title="Configure parameters"
          >
            ⚙️
          </button>
        </div>

        <div className="node-body">
          <div className="node-category">{data.category.replace('_', ' ')}</div>
          {Object.keys(data.parameters || {}).length > 0 && (
            <div className="node-params-count">
              {Object.keys(data.parameters).length} parameter
              {Object.keys(data.parameters).length !== 1 ? 's' : ''} configured
            </div>
          )}
        </div>

        <Handle
          type="source"
          position={Position.Bottom}
          className="node-handle"
        />
      </div>

      {showConfig && (
        <ParameterConfig
          component={data}
          nodeId={id}
          onSave={handleConfigChange}
          onClose={() => setShowConfig(false)}
        />
      )}
    </>
  );
};

export default memo(ComponentNode);
