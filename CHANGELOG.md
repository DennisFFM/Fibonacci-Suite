# Changelog

All notable changes to Fibo Suite will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Command line interface with argument parsing
- Performance benchmarking tools
- Additional mathematical experiments
- Enhanced error handling

### Changed
- Improved memory management for large sequences
- Optimized algorithm performance
- Enhanced documentation

### Fixed
- Fixed f-string warnings in code
- Improved precision handling for very large numbers
- Fixed export functionality for large datasets

## [1.0.0] - 2024-01-15

### Added
- Initial release of Fibo Suite
- Core Fibonacci calculation functionality
- Support for arbitrarily large numbers using Decimal arithmetic
- Standard Fibonacci sequences starting from 1
- Custom start value sequences
- Iterative calculation mode for memory efficiency
- Progress-only mode for very large calculations

### Advanced Calculation Modes
- Tribonacci numbers: T(n) = T(n-1) + T(n-2) + T(n-3)
- Lucas numbers: L(n) = L(n-1) + L(n-2), L(0)=2, L(1)=1
- Generalized Fibonacci sequences with custom start values
- Negative Fibonacci numbers: F(-n) = (-1)^(n+1) * F(n)
- Optimized algorithms: Matrix exponentiation, fast doubling, Binet's formula

### Mathematical Analysis
- Golden ratio convergence analysis
- Prime number identification and analysis
- Digital root pattern analysis
- Modulo pattern analysis for various moduli
- Palindrome detection
- Growth rate analysis

### Visualization Features
- Growth rate graphs showing convergence to golden ratio
- Digit count evolution over sequence
- Modulo pattern plots for different moduli
- Digital root cycle analysis
- Golden ratio convergence error plots
- Experimental Fibonacci spiral visualization

### Export Capabilities
- JSON export with complete data and analysis
- CSV export with indices and digit counts
- LaTeX export for mathematical documents
- Binary export for compact data storage

### Interactive Features
- Real-time calculation with progress tracking
- Interactive mathematical property explorer
- Performance testing and algorithm comparison
- Custom mathematical experiments

### Technical Features
- High-precision arithmetic (1 million digit precision)
- Memory-efficient iterative calculations
- Automatic memory optimization
- Progress tracking for large calculations
- Comprehensive error handling

### Documentation
- Comprehensive README with usage examples
- Detailed usage guide
- Mathematical concept explanations
- Performance optimization tips
- Troubleshooting guide

### Development Tools
- Complete test suite
- Code quality tools (flake8, black, isort)
- Development environment setup
- Package distribution support
- GitHub project structure

---

## Version History

- **1.0.0**: Initial release with comprehensive Fibonacci calculation and analysis features
- **Unreleased**: Future improvements and enhancements

## Contributing

To contribute to this project, please see the [Contributing Guidelines](CONTRIBUTING.md).

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details. 