import React, { useState } from 'react';
import './CodeViewer.css';

const CodeViewer = ({ code, onClose }) => {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(code);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleDownload = () => {
    const blob = new Blob([code], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'sklearn_pipeline.py';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  return (
    <div className="code-viewer-overlay" onClick={onClose}>
      <div className="code-viewer" onClick={(e) => e.stopPropagation()}>
        <div className="code-viewer-header">
          <h2>Generated Pipeline Code</h2>
          <button onClick={onClose} className="close-btn">
            ✕
          </button>
        </div>

        <div className="code-viewer-toolbar">
          <button onClick={handleCopy} className="toolbar-btn">
            {copied ? '✓ Copied!' : '📋 Copy'}
          </button>
          <button onClick={handleDownload} className="toolbar-btn">
            💾 Download
          </button>
        </div>

        <div className="code-content">
          <pre>
            <code>{code}</code>
          </pre>
        </div>

        <div className="code-viewer-footer">
          <p>💡 Copy this code and use it in your Python project!</p>
        </div>
      </div>
    </div>
  );
};

export default CodeViewer;
