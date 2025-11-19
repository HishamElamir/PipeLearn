import React, { useState } from 'react';
import './ParameterConfig.css';

const ParameterConfig = ({ component, nodeId, onSave, onClose }) => {
  const [parameters, setParameters] = useState(component.parameters || {});

  const handleChange = (paramName, value) => {
    setParameters((prev) => ({
      ...prev,
      [paramName]: value,
    }));
  };

  const handleSave = () => {
    onSave(parameters);
  };

  const renderParameterInput = (paramName, paramConfig) => {
    const value = parameters[paramName] ?? paramConfig.default;

    switch (paramConfig.type) {
      case 'boolean':
        return (
          <label className="checkbox-label">
            <input
              type="checkbox"
              checked={value}
              onChange={(e) => handleChange(paramName, e.target.checked)}
            />
            <span>{value ? 'True' : 'False'}</span>
          </label>
        );

      case 'number':
        return (
          <input
            type="number"
            value={value ?? ''}
            onChange={(e) => handleChange(paramName, e.target.value ? parseFloat(e.target.value) : null)}
            placeholder={`Default: ${paramConfig.default ?? 'None'}`}
            className="param-input"
          />
        );

      case 'select':
        return (
          <select
            value={value ?? paramConfig.default}
            onChange={(e) => handleChange(paramName, e.target.value)}
            className="param-select"
          >
            {paramConfig.options.map((option) => (
              <option key={option} value={option}>
                {option}
              </option>
            ))}
          </select>
        );

      case 'tuple':
        const tupleValue = value || paramConfig.default || [0, 1];
        return (
          <div className="tuple-input">
            <input
              type="number"
              value={tupleValue[0]}
              onChange={(e) =>
                handleChange(paramName, [parseFloat(e.target.value), tupleValue[1]])
              }
              className="param-input tuple-item"
            />
            <span>to</span>
            <input
              type="number"
              value={tupleValue[1]}
              onChange={(e) =>
                handleChange(paramName, [tupleValue[0], parseFloat(e.target.value)])
              }
              className="param-input tuple-item"
            />
          </div>
        );

      default:
        return (
          <input
            type="text"
            value={value ?? ''}
            onChange={(e) => handleChange(paramName, e.target.value)}
            placeholder={`Default: ${paramConfig.default ?? 'None'}`}
            className="param-input"
          />
        );
    }
  };

  const parametersList = Object.entries(component.parameters || {});

  return (
    <div className="parameter-config-overlay" onClick={onClose}>
      <div className="parameter-config" onClick={(e) => e.stopPropagation()}>
        <div className="config-header">
          <h3>Configure {component.label}</h3>
          <button onClick={onClose} className="close-button">
            ✕
          </button>
        </div>

        <div className="config-description">{component.description}</div>

        {parametersList.length > 0 ? (
          <div className="parameters-list">
            {parametersList.map(([paramName, paramConfig]) => (
              <div key={paramName} className="parameter-item">
                <label className="parameter-label">
                  <span className="param-name">{paramName}</span>
                  <span className="param-description">{paramConfig.description}</span>
                </label>
                <div className="parameter-input">
                  {renderParameterInput(paramName, paramConfig)}
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="no-parameters">
            This component has no configurable parameters.
          </div>
        )}

        <div className="config-footer">
          <button onClick={onClose} className="btn btn-cancel">
            Cancel
          </button>
          <button onClick={handleSave} className="btn btn-save">
            Save
          </button>
        </div>
      </div>
    </div>
  );
};

export default ParameterConfig;
