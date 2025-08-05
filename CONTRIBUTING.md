# Contributing to Fibo Suite

Thank you for your interest in contributing to Fibo Suite! This document provides guidelines and information for contributors.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Code Style](#code-style)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Feature Requests](#feature-requests)

## Code of Conduct

This project and its participants are governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps which reproduce the problem**
- **Provide specific examples to demonstrate the steps**
- **Describe the behavior you observed after following the steps**
- **Explain which behavior you expected to see instead and why**
- **Include details about your configuration and environment**

### Suggesting Enhancements

If you have a suggestion for a new feature or enhancement, please:

- **Use a clear and descriptive title**
- **Provide a step-by-step description of the proposed enhancement**
- **Provide specific examples to demonstrate the steps**
- **Describe the current behavior and explain which behavior you expected to see instead**

### Pull Requests

- Fork the repo and create your branch from `main`
- If you've added code that should be tested, add tests
- If you've changed APIs, update the documentation
- Ensure the test suite passes
- Make sure your code follows the style guidelines
- Issue that pull request!

## Development Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)
- git

### Setup Steps

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/yourusername/fibo-suite.git
   cd fibo-suite
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements-dev.txt
   ```

4. **Install in development mode**
   ```bash
   pip install -e .
   ```

### Using Makefile

For convenience, you can use the provided Makefile:

```bash
# Setup development environment
make setup-dev

# Run tests
make test

# Run linting
make lint

# Format code
make format

# Run the application
make run
```

## Code Style

### Python Style Guide

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines:

- Use 4 spaces for indentation
- Maximum line length of 88 characters (Black formatter)
- Use descriptive variable names
- Add docstrings for all functions and classes
- Use type hints where appropriate

### Import Organization

We use `isort` for import organization:

```python
# Standard library imports
import os
import sys
from datetime import datetime

# Third-party imports
import matplotlib.pyplot as plt
import numpy as np

# Local imports
from fibosuite import generate_fibonacci_sequence
```

### Code Formatting

We use `black` for code formatting:

```bash
# Format code
black fibosuite.py

# Check formatting
black --check fibosuite.py
```

### Linting

We use `flake8` for linting:

```bash
# Run linting
flake8 fibosuite.py
```

## Testing

### Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_fibonacci.py -v

# Run with coverage
python -m pytest tests/ --cov=fibosuite --cov-report=html
```

### Writing Tests

- Tests should be in the `tests/` directory
- Test files should be named `test_*.py`
- Test functions should be named `test_*`
- Use descriptive test names
- Include both positive and negative test cases

Example test:

```python
def test_generate_fibonacci_sequence():
    """Test Fibonacci sequence generation"""
    sequence = generate_fibonacci_sequence(1, 10)
    expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert sequence == expected
```

## Pull Request Process

1. **Update the README.md** with details of changes if applicable
2. **Update the CHANGELOG.md** with a note describing the change
3. **Update the documentation** if you've changed APIs
4. **Add tests** for any new functionality
5. **Ensure all tests pass** and code follows style guidelines
6. **Submit the pull request** with a clear description of the changes

### Pull Request Template

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] My code follows the style guidelines of this project
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
```

## Reporting Bugs

### Before Submitting a Bug Report

- Check the existing issues to see if the bug has already been reported
- Try to reproduce the bug with the latest version
- Check if the bug is related to your environment

### Bug Report Template

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
 - OS: [e.g. macOS, Windows, Linux]
 - Python Version: [e.g. 3.8, 3.9, 3.10]
 - Fibo Suite Version: [e.g. 1.0.0]

**Additional context**
Add any other context about the problem here.
```

## Feature Requests

### Before Submitting a Feature Request

- Check the existing issues to see if the feature has already been requested
- Consider if the feature aligns with the project's goals
- Think about the implementation complexity

### Feature Request Template

```markdown
**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is.

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Additional context**
Add any other context or screenshots about the feature request here.
```

## Getting Help

If you need help with contributing:

- Check the documentation in the `docs/` directory
- Review existing issues and pull requests
- Ask questions in the issue tracker
- Join our community discussions

## Recognition

Contributors will be recognized in:

- The project README
- Release notes
- The CHANGELOG file

Thank you for contributing to Fibo Suite! 