import React from 'react';
import './ComponentPanel.css';

const ComponentPanel = ({ components }) => {
  const onDragStart = (event, componentType, category) => {
    const componentData = components[category][componentType];
    event.dataTransfer.setData('application/reactflow', JSON.stringify({
      type: 'sklearnComponent',
      componentType,
      category,
      label: componentType,
      description: componentData.description,
      parameters: componentData.parameters
    }));
    event.dataTransfer.effectAllowed = 'move';
  };

  const getCategoryIcon = (category) => {
    const icons = {
      preprocessing: '⚙️',
      feature_selection: '🎯',
      decomposition: '📊',
      estimators: '🤖',
      imputation: '🔧'
    };
    return icons[category] || '📦';
  };

  const getCategoryTitle = (category) => {
    return category.split('_').map(word =>
      word.charAt(0).toUpperCase() + word.slice(1)
    ).join(' ');
  };

  return (
    <div className="component-panel">
      <div className="component-panel-header">
        <h2>Components</h2>
        <p>Drag and drop to canvas</p>
      </div>

      <div className="component-categories">
        {Object.entries(components).map(([category, categoryComponents]) => (
          <div key={category} className="component-category">
            <h3 className="category-title">
              <span className="category-icon">{getCategoryIcon(category)}</span>
              {getCategoryTitle(category)}
            </h3>
            <div className="component-list">
              {Object.entries(categoryComponents).map(([componentType, component]) => (
                <div
                  key={componentType}
                  className="component-item"
                  draggable
                  onDragStart={(e) => onDragStart(e, componentType, category)}
                  title={component.description}
                >
                  <div className="component-name">{componentType}</div>
                  <div className="component-description">{component.description}</div>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ComponentPanel;
