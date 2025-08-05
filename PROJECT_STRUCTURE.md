# Fibo Suite - Project Structure

This document provides an overview of the Fibo Suite project structure and organization.

## Directory Structure

```
fibo-suite/
├── README.md                    # Main project documentation
├── CHANGELOG.md                 # Version history and changes
├── CONTRIBUTING.md              # Contribution guidelines
├── LICENSE                      # MIT License
├── PROJECT_STRUCTURE.md         # This file
├── setup.py                     # Package setup and distribution
├── requirements.txt             # Core dependencies
├── requirements-dev.txt         # Development dependencies
├── Makefile                     # Development automation
├── .gitignore                   # Git ignore patterns
├── fibosuite.py                 # Main application file
├── tests/                       # Test suite
│   ├── __init__.py
│   └── test_fibonacci.py       # Fibonacci function tests
└── docs/                        # Documentation
    └── USAGE.md                # Detailed usage guide
```

## File Descriptions

### Core Application Files

- **`fibosuite.py`**: Main application file containing all Fibonacci calculation and analysis functionality
  - Core Fibonacci calculation functions
  - Mathematical analysis tools
  - Visualization capabilities
  - Export functionality
  - Interactive menu system

### Documentation Files

- **`README.md`**: Comprehensive project overview with features, installation, and usage instructions
- **`CHANGELOG.md`**: Version history and change tracking
- **`CONTRIBUTING.md`**: Guidelines for contributors
- **`PROJECT_STRUCTURE.md`**: This file - project organization overview
- **`docs/USAGE.md`**: Detailed usage guide with examples and troubleshooting

### Configuration Files

- **`setup.py`**: Package distribution configuration
- **`requirements.txt`**: Core Python dependencies
- **`requirements-dev.txt`**: Development and testing dependencies
- **`Makefile`**: Development automation commands
- **`.gitignore`**: Git ignore patterns for Python projects

### Testing

- **`tests/`**: Test suite directory
  - **`__init__.py`**: Package initialization
  - **`test_fibonacci.py`**: Unit tests for Fibonacci functions

## Key Features by File

### `fibosuite.py` - Main Application

#### Core Functions
- `generate_fibonacci_sequence()`: Generate Fibonacci sequences
- `is_fibonacci_number()`: Validate Fibonacci numbers
- `calculate_sum_and_average()`: Mathematical analysis
- `format_large_number()`: Number formatting

#### Advanced Calculation Modes
- `calculate_tribonacci_sequence()`: Tribonacci numbers
- `calculate_lucas_sequence()`: Lucas numbers
- `calculate_generalized_fibonacci()`: Custom start values
- `calculate_negative_fibonacci()`: Negative Fibonacci

#### Mathematical Analysis
- `analyze_fibonacci_sequence()`: Comprehensive analysis
- `is_prime()`: Prime number detection
- `calculate_digital_root()`: Digital root calculation
- `find_modulo_cycle()`: Modulo pattern analysis

#### Visualization
- `plot_growth_rate()`: Golden ratio convergence
- `plot_digit_count()`: Digit evolution
- `plot_modulo_patterns()`: Modulo visualization
- `plot_digital_roots()`: Digital root cycles

#### Export Functions
- `export_fibonacci_data()`: Main export function
- `export_to_json()`: JSON export
- `export_to_csv()`: CSV export
- `export_to_latex()`: LaTeX export
- `export_to_binary()`: Binary export

#### Interactive Features
- `main()`: Main application loop
- `display_menu()`: Interactive menu
- `handle_*()`: Menu option handlers
- `handle_interactive_explorer()`: Real-time exploration

### `tests/test_fibonacci.py` - Test Suite

#### Test Classes
- `TestFibonacciFunctions`: Main test class
- `test_is_fibonacci_number()`: Fibonacci validation tests
- `test_generate_fibonacci_sequence()`: Sequence generation tests
- `test_calculate_sum_and_average()`: Mathematical function tests
- `test_format_large_number()`: Formatting function tests

### `Makefile` - Development Automation

#### Common Commands
- `make install`: Install dependencies
- `make test`: Run test suite
- `make lint`: Run code quality checks
- `make format`: Format code
- `make run`: Run application
- `make clean`: Clean generated files

#### Development Commands
- `make setup-dev`: Setup development environment
- `make install-dev`: Install development dependencies
- `make package`: Create distribution package
- `make docs`: Generate documentation

## Dependencies

### Core Dependencies (`requirements.txt`)
- **matplotlib**: Visualization (optional)
- **numpy**: Numerical computations (optional)

### Development Dependencies (`requirements-dev.txt`)
- **pytest**: Testing framework
- **flake8**: Code linting
- **black**: Code formatting
- **isort**: Import sorting
- **mypy**: Type checking
- **sphinx**: Documentation generation

## Configuration

### Environment Variables
- `FIBO_SUITE_PRECISION`: Decimal precision (default: 1000000)
- `FIBO_SUITE_MAX_DIGITS`: String conversion limit (default: 10000000)
- `FIBO_SUITE_OUTPUT_DIR`: Default output directory

### Application Settings
- String conversion limit: 10 million digits
- Decimal precision: 1 million digits
- Iterative threshold: 10,000 numbers
- Progress threshold: 100,000 numbers

## Development Workflow

### Setup
```bash
git clone https://github.com/yourusername/fibo-suite.git
cd fibo-suite
make setup-dev
```

### Development
```bash
make format          # Format code
make lint           # Check code quality
make test           # Run tests
make run            # Run application
```

### Testing
```bash
make test           # Run all tests
python -m pytest tests/ -v  # Verbose test output
python -m pytest tests/ --cov=fibosuite  # With coverage
```

### Distribution
```bash
make package        # Create distribution package
make clean          # Clean generated files
```

## Code Organization

### Function Categories
1. **Core Calculation**: Fibonacci sequence generation
2. **Mathematical Analysis**: Prime detection, digital roots, etc.
3. **Visualization**: Plotting and graphing functions
4. **Export**: Data export in various formats
5. **Interactive**: Menu system and user interaction
6. **Utility**: Helper functions and formatting

### Code Style
- Follows PEP 8 guidelines
- Uses type hints where appropriate
- Comprehensive docstrings
- Consistent naming conventions
- Modular design

## Future Enhancements

### Planned Features
- Command line interface with argument parsing
- Web interface using Flask/FastAPI
- GUI interface using tkinter or PyQt
- Mobile app using Kivy
- Plugin system for extensibility
- Database integration for large datasets
- Cloud deployment support

### Architecture Improvements
- Separation of concerns (calculation, analysis, UI)
- Plugin architecture for new algorithms
- Configuration management system
- Logging and monitoring
- Performance profiling tools

## Contributing

See `CONTRIBUTING.md` for detailed guidelines on:
- Code style and standards
- Testing requirements
- Pull request process
- Bug reporting
- Feature requests

## License

This project is licensed under the MIT License - see `LICENSE` for details. 