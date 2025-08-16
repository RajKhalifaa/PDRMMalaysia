# 🤝 Contributing to PDRM Social Media Analytics Dashboard

Thank you for your interest in contributing to the PDRM Social Media Analytics Dashboard! This document provides guidelines for contributing to this government analytics project.

## 🚀 How to Contribute

### 1. 🍴 Fork the Repository

Click the "Fork" button at the top right of the repository page.

### 2. 🏠 Clone Your Fork

```bash
git clone https://github.com/yourusername/PDRM-Social-Scan.git
cd PDRM-Social-Scan
```

### 3. 🌿 Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### 4. 🔧 Set Up Development Environment

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 5. 💻 Make Your Changes

- Follow the coding standards outlined below
- Write tests for new functionality
- Update documentation as needed

### 6. ✅ Test Your Changes

```bash
# Run the application
streamlit run app.py --server.port 5000

# Test ML models
python scripts/test_models.py
```

### 7. 📝 Commit Your Changes

```bash
git add .
git commit -m "feat: add your feature description"
```

### 8. 🚀 Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## 📋 Contribution Types

### 🐛 Bug Fixes

- Fix existing issues in the codebase
- Include tests to prevent regression
- Update documentation if necessary

### ✨ New Features

- Add new analytics capabilities
- Improve ML model performance
- Enhance user interface components
- Extend data visualization options

### 📚 Documentation

- Improve README and documentation
- Add code comments and docstrings
- Create tutorials and guides
- Update API documentation

### 🎨 UI/UX Improvements

- Enhance dashboard design
- Improve user experience
- Add accessibility features
- Optimize responsive design

## 📝 Coding Standards

### 🐍 Python Code Style

- Follow **PEP 8** guidelines
- Use **type hints** where applicable
- Write comprehensive **docstrings**
- Maximum line length: **88 characters**

### 📁 File Organization

```
src/          # Core application modules
scripts/      # Utility scripts
models/       # ML model files
data/         # Dataset files
assets/       # Static resources
docs/         # Documentation
```

### 🔤 Naming Conventions

- **Functions**: `snake_case`
- **Classes**: `PascalCase`
- **Variables**: `snake_case`
- **Constants**: `UPPER_CASE`
- **Files**: `snake_case.py`

### 📄 Documentation Requirements

- All functions must have docstrings
- Include parameter and return type descriptions
- Add usage examples for complex functions
- Update README for new features

Example:

```python
def analyze_sentiment(text: str, model_path: str = "models/sentiment_model.pkl") -> dict:
    """
    Analyze sentiment of given text using trained ML model.

    Args:
        text (str): Input text to analyze
        model_path (str): Path to sentiment analysis model

    Returns:
        dict: Sentiment analysis results with confidence scores

    Example:
        >>> result = analyze_sentiment("PDRM officers are very helpful")
        >>> print(result['sentiment'])  # 'positive'
    """
    # Implementation here
    pass
```

## 🧪 Testing Guidelines

### Unit Tests

- Write tests for all new functions
- Test edge cases and error conditions
- Maintain high test coverage
- Use descriptive test names

### Integration Tests

- Test complete workflows
- Verify ML model performance
- Test dashboard functionality
- Validate data processing pipelines

### Performance Tests

- Monitor application response times
- Test with large datasets
- Verify memory usage
- Check visualization rendering speed

## 🚨 Security Considerations

### Data Privacy

- Never commit sensitive data
- Use environment variables for API keys
- Follow GDPR/Malaysian data protection laws
- Sanitize all user inputs

### Code Security

- Validate all external inputs
- Use secure coding practices
- Regular dependency updates
- No hardcoded credentials

## 📊 ML Model Contributions

### Model Improvements

- Document model architecture changes
- Provide performance benchmarks
- Include cross-validation results
- Explain feature engineering decisions

### New Models

- Follow existing model structure
- Include training and evaluation scripts
- Provide model documentation
- Add to ML performance dashboard

## 🎨 UI/UX Guidelines

### Design Principles

- Maintain PDRM branding consistency
- Ensure accessibility compliance
- Follow government UI standards
- Optimize for different screen sizes

### Color Scheme

- Primary: PDRM Blue (`#1f4e79`)
- Secondary: Light Blue (`#2d5aa0`)
- Accent: Gold (`#ffd700`)
- Background: Light Gray (`#f8f9fa`)

## 📋 Pull Request Guidelines

### PR Title Format

```
type(scope): brief description

Examples:
feat(dashboard): add real-time sentiment monitoring
fix(ml): resolve model loading error
docs(readme): update installation instructions
```

### PR Description Template

```markdown
## Description

Brief description of changes

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing

- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Screenshots (if UI changes)

Add screenshots here

## Checklist

- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/updated
```

## 🏷️ Issue Guidelines

### Bug Reports

- Use clear, descriptive titles
- Include steps to reproduce
- Provide error messages/screenshots
- Specify environment details

### Feature Requests

- Describe the proposed feature
- Explain the use case/benefit
- Consider implementation complexity
- Discuss potential alternatives

## 🔄 Release Process

### Version Numbering

Follow semantic versioning (MAJOR.MINOR.PATCH):

- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

### Release Checklist

- [ ] All tests passing
- [ ] Documentation updated
- [ ] Change log updated
- [ ] Version bumped
- [ ] Security review completed

## 📞 Getting Help

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: Questions and general discussion
- **Email**: Technical support and private discussions

### Code Review Process

1. Submit pull request
2. Automated tests run
3. Code review by maintainers
4. Address feedback
5. Merge after approval

## 🎯 Roadmap

### Current Priorities

1. Enhanced AI integration
2. Mobile responsiveness
3. Performance optimization
4. Advanced analytics features

### Future Goals

- Real-time data streaming
- Advanced ML models
- API development
- Mobile application

## 🙏 Recognition

Contributors will be recognized in:

- README.md acknowledgments
- Release notes
- Project documentation
- Annual project reports

---

Thank you for contributing to the PDRM Social Media Analytics Dashboard! Your contributions help improve public safety and law enforcement capabilities in Malaysia. 🇲🇾
