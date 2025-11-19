# Contributing to PipeLearn

Thank you for your interest in contributing to PipeLearn! This document provides guidelines and instructions for contributing.

## Code of Conduct

Be respectful, inclusive, and constructive in all interactions.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable
- Your environment (OS, Python version, Node version)

### Suggesting Features

Feature requests are welcome! Please include:
- Clear description of the feature
- Use case and benefits
- Potential implementation approach

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   - Ensure backend tests pass
   - Test frontend functionality
   - Check for console errors

5. **Commit your changes**
   ```bash
   git commit -m "feat: add amazing feature"
   ```

   Use conventional commit messages:
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation
   - `style:` for formatting
   - `refactor:` for code restructuring
   - `test:` for adding tests
   - `chore:` for maintenance

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Provide a clear description
   - Reference any related issues
   - Include screenshots for UI changes

## Development Setup

### Backend Development

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Frontend Development

```bash
cd frontend
npm install
npm start
```

## Project Structure

```
PipeLearn/
├── backend/
│   ├── app.py                    # FastAPI application
│   ├── components.py             # sklearn component catalog
│   ├── pipeline_generator.py    # Code generation
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── components/           # React components
    │   ├── App.js               # Main application
    │   └── index.js
    └── package.json
```

## Adding New Components

To add a new sklearn component:

1. **Edit `backend/components.py`**

```python
"NewComponent": {
    "class": "sklearn.module.NewComponent",
    "description": "Clear description",
    "parameters": {
        "param_name": {
            "type": "number|boolean|select|string|tuple",
            "default": default_value,
            "description": "Parameter description",
            "options": ["opt1", "opt2"]  # For select type
        }
    },
    "input": "numeric|categorical",
    "output": "numeric|prediction"
}
```

2. **Test the component**
   - Restart the backend
   - Verify it appears in the UI
   - Test parameter configuration
   - Generate code and verify output

3. **Update documentation**
   - Add to README.md component list
   - Create example in EXAMPLES.md

## Code Style

### Python (Backend)
- Follow PEP 8
- Use type hints where possible
- Add docstrings for functions
- Keep functions focused and small

### JavaScript (Frontend)
- Use functional components with hooks
- Follow React best practices
- Use meaningful variable names
- Add comments for complex logic

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Documentation

When adding features:
- Update README.md
- Add examples to EXAMPLES.md
- Update API documentation if needed
- Add inline code comments

## Questions?

Feel free to:
- Open an issue for discussion
- Ask questions in pull requests
- Reach out to maintainers

Thank you for contributing to PipeLearn!
