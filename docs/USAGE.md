# Fibo Suite - Usage Guide

## Quick Start

### Basic Usage
```bash
# Run the interactive application
python fibosuite.py

# Calculate standard Fibonacci sequence (10 numbers)
python fibosuite.py --standard --count 10

# Calculate with custom start value
python fibosuite.py --custom --start 8 --count 20
```

## Interactive Menu Options

### 1. Standard Fibonacci Calculation
- Calculate classic Fibonacci sequences starting from 1
- Choose between full output or progress-only mode
- Export results to console or file

### 2. Extended Calculation Modes
- **Tribonacci Numbers**: T(n) = T(n-1) + T(n-2) + T(n-3)
- **Lucas Numbers**: L(n) = L(n-1) + L(n-2), L(0)=2, L(1)=1
- **Generalized Fibonacci**: Custom start values a, b
- **Negative Fibonacci**: F(-n) = (-1)^(n+1) * F(n)
- **Optimized Algorithms**: Matrix exponentiation, fast doubling, Binet's formula

### 3. Fibonacci Analysis
- Golden ratio convergence analysis
- Prime number identification
- Digital root pattern analysis
- Modulo pattern analysis
- Palindrome detection
- Growth rate analysis

### 4. Visualization
- Growth rate graphs
- Digit count evolution
- Modulo pattern plots
- Digital root cycles
- Golden ratio convergence plots
- Fibonacci spiral (experimental)

### 5. Export Functions
- **JSON**: Complete data with analysis results
- **CSV**: Fibonacci numbers with indices and digit counts
- **LaTeX**: Mathematical document with analysis
- **Binary**: Compact binary data format

### 6. Interactive Explorer
- Real-time calculation
- Mathematical property exploration
- Performance testing
- Custom experiments

## Advanced Features

### Memory Management
For large sequences (>10,000 numbers):
- Use iterative mode to minimize memory usage
- Enable progress-only mode for very large calculations
- Monitor system resources

### Precision Settings
The application uses high-precision arithmetic:
- String conversion limit: 10 million digits
- Decimal precision: 1 million digits
- Automatic precision adjustment for large numbers

### Performance Optimization
- **Standard Iteration**: O(n) time, O(n) space
- **Matrix Exponentiation**: O(log n) time, O(1) space
- **Fast Doubling**: O(log n) time, O(1) space
- **Binet's Formula**: O(1) time, O(1) space (approximation)

## Mathematical Concepts

### Golden Ratio
The ratio between consecutive Fibonacci numbers converges to φ:
```
φ = (1 + √5) / 2 ≈ 1.618033988749
```

### Digital Roots
Digital root is the sum of digits until a single digit is obtained:
- Example: 123 → 1+2+3 = 6
- Fibonacci digital roots form cyclic patterns

### Modulo Analysis
Study remainder patterns for various moduli:
- Modulo 2: Even/odd patterns
- Modulo 3, 5, 7: Prime factorization patterns
- Modulo 10: Last digit patterns

## Troubleshooting

### Common Issues

**Matplotlib not available:**
```
⚠️  matplotlib not available - visualization disabled
💡 Install matplotlib with: pip install matplotlib
```

**Large number calculations:**
- Use iterative mode for sequences > 10,000 numbers
- Enable progress-only mode for very large calculations
- Monitor memory usage for extremely large sequences

**Export errors:**
- Ensure write permissions in target directory
- Check available disk space for large exports
- Verify file path validity

### Performance Tips

1. **For small sequences (<1000)**: Use standard mode for full analysis
2. **For medium sequences (1000-10000)**: Use iterative mode for memory efficiency
3. **For large sequences (>10000)**: Use progress-only mode
4. **For visualization**: Install matplotlib for graphs and plots
5. **For export**: Choose appropriate format based on data size

## Examples

### Standard Fibonacci Sequence
```
1. 1
2. 1
3. 2
4. 3
5. 5
6. 8
7. 13
8. 21
9. 34
10. 55
```

### Golden Ratio Analysis
```
Golden Ratio Analysis:
   Last Ratio: 1.618033988749
   Theoretical Value: 1.618033988749
   Deviation: 0.000000000000
```

### Export Example (JSON)
```json
{
  "metadata": {
    "export_date": "2024-01-15T10:30:00",
    "number_count": 100,
    "largest_number": "354224848179261915075",
    "smallest_number": "1"
  },
  "sequence": [1, 1, 2, 3, 5, ...],
  "analysis": {
    "golden_ratio": {...},
    "prime_numbers": {...},
    "digital_roots": {...}
  }
}
```

## Command Line Reference

### Basic Commands
```bash
python fibosuite.py                    # Interactive mode
python fibosuite.py --help            # Show help
python fibosuite.py --version         # Show version
```

### Calculation Commands
```bash
python fibosuite.py --standard --count 100
python fibosuite.py --custom --start 8 --count 50
python fibosuite.py --tribonacci --count 20
python fibosuite.py --lucas --count 30
```

### Export Commands
```bash
python fibosuite.py --export json --count 1000 --output data.json
python fibosuite.py --export csv --count 500 --output data.csv
python fibosuite.py --export latex --count 200 --output report.tex
```

### Analysis Commands
```bash
python fibosuite.py --analyze --count 500
python fibosuite.py --visualize --count 1000
python fibosuite.py --performance --count 10000
```

## Configuration

### Environment Variables
```bash
export FIBO_SUITE_PRECISION=1000000    # Decimal precision
export FIBO_SUITE_MAX_DIGITS=10000000  # String conversion limit
export FIBO_SUITE_OUTPUT_DIR=./output  # Default output directory
```

### Configuration File
Create `fibo_suite.conf`:
```ini
[precision]
decimal_precision = 1000000
string_max_digits = 10000000

[output]
default_directory = ./output
default_format = json

[performance]
iterative_threshold = 10000
progress_threshold = 100000
```

## Integration

### Python API
```python
from fibosuite import generate_fibonacci_sequence, analyze_fibonacci_sequence

# Generate sequence
sequence = generate_fibonacci_sequence(1, 100)

# Analyze sequence
analysis = analyze_fibonacci_sequence(sequence)

# Export data
export_fibonacci_data(sequence, analysis, "json", "output.json")
```

### Command Line Integration
```bash
# Pipe output to other tools
python fibosuite.py --standard --count 100 | grep "prime"

# Use in scripts
python fibosuite.py --export csv --count 1000 > fibonacci_data.csv
```

## Support

For additional help:
- Check the README.md file
- Review the troubleshooting section
- Open an issue on GitHub
- Check the documentation in the docs/ directory 