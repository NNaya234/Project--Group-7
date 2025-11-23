# Contributing to Inventory Management System

Thank you for your interest in contributing to the Inventory Management System! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Focus on the code, not the person
- Help others learn and grow
- Report inappropriate behavior

## Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/yourusername/inventory-management-system.git
cd inventory-management-system

# Add upstream remote
git remote add upstream https://github.com/original/inventory-management-system.git
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black flake8 mypy
```

### 3. Create Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Use descriptive branch names:
- `feature/add-rest-api`
- `fix/barcode-validation-bug`
- `docs/update-readme`
- `refactor/database-layer`

## Development Workflow

### Making Changes

1. **Write tests first** (TDD approach recommended)
   ```bash
   pytest tests/test_your_feature.py -v
   ```

2. **Implement the feature**
   - Follow PEP 8 style guide
   - Add docstrings to all functions/classes
   - Use type hints where appropriate

3. **Run all tests**
   ```bash
   pytest tests/ -v
   pytest --cov=src tests/
   ```

4. **Format code**
   ```bash
   black src/ tests/ app.py
   ```

5. **Check for issues**
   ```bash
   flake8 src/ tests/ app.py
   mypy src/
   ```

### Commit Guidelines

```bash
# Good commit messages
git commit -m "Add REST API endpoint for product management"
git commit -m "Fix barcode checksum validation for EAN-13"
git commit -m "Update documentation for CSV export"

# Bad commit messages
git commit -m "Fix bug"
git commit -m "Update stuff"
```

**Commit message format:**
```
<type>: <subject>

<body>

<footer>
```

**Types:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `refactor:` Code refactoring
- `test:` Test additions/updates
- `style:` Code style changes

**Example:**
```
feat: Add REST API endpoint for products

Add GET /api/products endpoint to retrieve all products.
- Add FastAPI dependency
- Create API router module
- Add comprehensive tests
- Update documentation

Fixes #123
```

## Testing Requirements

### Test Coverage

- Minimum 80% code coverage
- All new features must have tests
- All bug fixes must have tests

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_inventory.py

# Run specific test
pytest tests/test_inventory.py::TestInventoryManager::test_add_product

# Run with coverage
pytest --cov=src tests/

# Generate HTML coverage report
pytest --cov=src --cov-report=html tests/
```

### Writing Tests

```python
"""Example test file."""
import pytest
from src.inventory import InventoryManager


@pytest.fixture
def inventory():
    """Fixture providing inventory manager."""
    # Setup
    mgr = InventoryManager(db_path="data/test.db")
    yield mgr
    # Teardown
    import os
    if os.path.exists("data/test.db"):
        os.remove("data/test.db")


class TestNewFeature:
    """Test cases for new feature."""
    
    def test_feature_works(self, inventory):
        """Test that feature works as expected."""
        # Arrange
        test_data = {"key": "value"}
        
        # Act
        result = inventory.new_method(test_data)
        
        # Assert
        assert result == expected_value
```

## Code Style

### Python Style Guide (PEP 8)

```python
# Good
def add_product(name: str, quantity: int) -> Dict:
    """Add a product to inventory.
    
    Args:
        name: Product name
        quantity: Initial quantity
        
    Returns:
        Product dictionary
    """
    if not name:
        raise ValueError("Name is required")
    
    product = {"name": name, "quantity": quantity}
    return product


# Bad
def add_product(name,quantity):
    if not name: raise ValueError("Name is required")
    product={'name': name, 'quantity': quantity}
    return product
```

### Docstring Format

```python
def function(arg1: str, arg2: int) -> bool:
    """Brief description.
    
    Longer description explaining what the function does
    and any important details.
    
    Args:
        arg1: Description of arg1
        arg2: Description of arg2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When something is invalid
        TypeError: When type is wrong
    """
    pass
```

### Type Hints

```python
from typing import Dict, List, Optional, Tuple

# Good
def search_products(query: str) -> List[Dict[str, str]]:
    """Search for products by query."""
    pass

def get_product(product_id: int) -> Optional[Dict]:
    """Get product or None if not found."""
    pass

def parse_barcode(barcode: str) -> Tuple[bool, Optional[str]]:
    """Parse barcode, return (is_valid, format)."""
    pass

# Avoid
def search_products(query):
    """Search for products by query."""
    pass
```

## Pull Request Process

### Before Submitting

1. **Update from upstream**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

3. **Create Pull Request**
   - Go to GitHub and create PR
   - Use the PR template
   - Link related issues

### PR Template

```markdown
## Description
Brief description of changes

## Related Issues
Fixes #(issue number)

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests added/updated
- [ ] Tests pass locally
- [ ] No new warnings

## Code Quality
- [ ] Follows PEP 8
- [ ] Docstrings added
- [ ] Type hints added
- [ ] Code formatted with black

## Checklist
- [ ] My code follows style guidelines
- [ ] I have performed self-review
- [ ] I have commented complex code
- [ ] I have updated documentation
- [ ] New tests added for changes
- [ ] All tests pass
```

### Responding to Feedback

- Be open to constructive criticism
- Ask for clarification if needed
- Make requested changes
- Push updates to same branch
- Respond to comments

## Release Process

1. Update version in `src/__init__.py`
2. Update `CHANGELOG.md`
3. Create release branch: `release/v1.0.0`
4. Create tag: `git tag -a v1.0.0 -m "Version 1.0.0"`
5. Push to upstream: `git push upstream main --tags`

## Project Structure

```
src/               # Production code
  ├── database.py  # Database layer
  ├── inventory.py # Business logic
  ├── barcode.py   # Barcode handling
  └── csv_exporter.py  # Export functionality

tests/             # Test suite
  ├── test_*.py    # Test files

app.py             # Streamlit application
setup.py           # Setup script
```

## Areas for Contribution

### High Priority
- REST API implementation
- User authentication
- Advanced reporting/charts
- Performance optimization

### Medium Priority
- Additional barcode formats
- Email notifications
- Mobile app
- Multi-language support

### Low Priority
- UI improvements
- Additional themes
- Documentation improvements
- Example scripts

## Documentation

When contributing:

1. **Code Documentation**
   - Add docstrings to all public functions
   - Use type hints
   - Add inline comments for complex logic

2. **README Updates**
   - Update if functionality changes
   - Add new features to feature list
   - Update API reference if needed

3. **Example Code**
   - Add usage examples
   - Update quick start if applicable

## Performance Considerations

When writing code:

1. **Database Queries**
   - Use indexes for frequently queried fields
   - Batch operations when possible
   - Avoid N+1 query problems

2. **Streamlit App**
   - Use `@st.cache` for expensive operations
   - Avoid recomputing values
   - Minimize widget updates

3. **Memory Usage**
   - Use generators for large datasets
   - Clean up resources properly
   - Monitor for memory leaks

## Security Considerations

1. **Input Validation**
   - Validate all user inputs
   - Sanitize SQL queries (use parameterized queries)
   - Check file permissions

2. **Data Protection**
   - Don't commit secrets/credentials
   - Use environment variables
   - Encrypt sensitive data if needed

3. **Dependencies**
   - Keep dependencies updated
   - Check for security vulnerabilities
   - Use `pip-audit` to scan

## Questions?

- Check existing issues/discussions
- Ask in GitHub Discussions
- Open an issue with "question" label

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🎉
