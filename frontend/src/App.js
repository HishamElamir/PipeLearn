import React, { useState, useCallback, useEffect } from 'react';
import PipelineEditor from './components/PipelineEditor';
import ComponentPanel from './components/ComponentPanel';
import CodeViewer from './components/CodeViewer';
import './App.css';
import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [components, setComponents] = useState({});
  const [generatedCode, setGeneratedCode] = useState('');
  const [showCode, setShowCode] = useState(false);
  const [error, setError] = useState(null);
  const [validationErrors, setValidationErrors] = useState([]);

  useEffect(() => {
    // Fetch available components from backend
    axios.get(`${API_URL}/api/components`)
      .then(response => {
        setComponents(response.data);
      })
      .catch(err => {
        console.error('Error fetching components:', err);
        setError('Failed to load components. Make sure the backend server is running.');
      });
  }, []);

  const handleGeneratePipeline = useCallback(async (nodes, edges) => {
    try {
      setError(null);
      setValidationErrors([]);

      // First validate
      const validationResponse = await axios.post(`${API_URL}/api/validate-pipeline`, {
        nodes,
        edges
      });

      if (!validationResponse.data.valid) {
        setValidationErrors(validationResponse.data.errors);
        setError('Pipeline validation failed. Please check the errors.');
        return;
      }

      if (validationResponse.data.warnings && validationResponse.data.warnings.length > 0) {
        console.warn('Pipeline warnings:', validationResponse.data.warnings);
      }

      // Generate code
      const response = await axios.post(`${API_URL}/api/generate-pipeline`, {
        nodes,
        edges
      });

      if (response.data.success) {
        setGeneratedCode(response.data.code);
        setShowCode(true);
      }
    } catch (err) {
      console.error('Error generating pipeline:', err);
      setError(err.response?.data?.detail || 'Failed to generate pipeline code');
    }
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>PipeLearn</h1>
        <p>Visual sklearn Pipeline Builder</p>
      </header>

      {error && (
        <div className="error-banner">
          <strong>Error:</strong> {error}
          {validationErrors.length > 0 && (
            <ul>
              {validationErrors.map((err, idx) => (
                <li key={idx}>{err}</li>
              ))}
            </ul>
          )}
        </div>
      )}

      <div className="App-content">
        <ComponentPanel components={components} />
        <PipelineEditor onGenerate={handleGeneratePipeline} />
      </div>

      {showCode && (
        <CodeViewer
          code={generatedCode}
          onClose={() => setShowCode(false)}
        />
      )}
    </div>
  );
}

export default App;
