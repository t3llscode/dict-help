# Installation Guide for dict-help

## Quick Installation

You have several options to install the dict-help package:

## Option 1: Install from Local Package (Recommended for Development)

If you're working with the source code locally:

```bash

# Navigate to the dict-help directory (project root)
cd path/to/dict-help

# Install in development mode (editable install)
pip install -e .
```

## Option 2: Install from Built Wheel

```bash

# Navigate to the dict-help directory (project root)
cd path/to/dict-help

# Install from the built wheel file
pip install dist/dict_help-1.0.0-py3-none-any.whl
```

## Option 3: Install from Source Distribution

```bash

# Navigate to the dict-help directory (project root)
cd path/to/dict-help

# Install from source
pip install .
```

## Usage Examples

After installation, you can use the package in your Python code:

```python
import dicthelp

# Example 1: Convert flat dictionary to nested
flat_dict = {
    "painting>>color": "red",
    "interior>>color": "blue", 
    "exterior>>color": "green",
    "exterior>>size>>x": 10,
    "exterior>>size>>y": 20,
}

nested_dict = dicthelp.nest(flat_dict, ">>")
print(nested_dict)

# Example 2: Convert nested dictionary back to flat
flat_again = dicthelp.flatten(nested_dict, ">>")
print(flat_again)

# Example 3: Integrate flat data into existing nested structure
original = {"painting": {"color": "red"}}
new_data = {"interior>>color": "blue", "painting>>style": "modern"}
integrated = dicthelp.nest_integrate(original, new_data, ">>", overwrite=False)
print(integrated)
```

## Publishing to PyPI (Optional)

If you want to publish this package to PyPI for public use:

1. **Create accounts**: Sign up at [PyPI](https://pypi.org) and [Test PyPI](https://test.pypi.org)

2. **Install twine** (if not already installed):
   ```bash
   pip install twine
   ```

3. **Upload to Test PyPI first** (recommended):
   ```bash
   twine upload --repository testpypi dist/*
   ```

4. **Upload to PyPI**:
   ```bash
   twine upload dist/*
   ```

5. **Install from PyPI**:
   ```bash
   pip install dict-help
   ```

## Development Setup

For contributing to the project:

```bash
# Clone/navigate to the project
cd path/to/dict-help

# Install development dependencies
pip install -r requirements-dev.txt

# Install in editable mode
pip install -e .

# Run tests
python -m tests.test_dicthelp
```

## Building the Package

To rebuild the package after making changes:

```bash
# Clean previous builds (optional)
rmdir /s build dist *.egg-info

# Build new distributions
python setup.py sdist bdist_wheel
```

## Requirements

- Python >= 3.7
- No additional runtime dependencies

The package is designed to be lightweight with no external dependencies.
