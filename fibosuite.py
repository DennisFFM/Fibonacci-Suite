#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fibo Suite - Advanced Fibonacci Calculation Application
Calculates Fibonacci sequences with various input and output options
Supports arbitrarily large numbers with precise arithmetic
Advanced features: Analysis, Export, Visualization, Optimizations
"""

import sys
import os
import json
import csv
import math
from datetime import datetime
from decimal import Decimal, getcontext


# Increase the limit for string conversion of very large numbers
sys.set_int_max_str_digits(10000000)  # 10 million digits

# Set the precision for Decimal to a very high number of digits
getcontext().prec = 1000000  # Increased from 10000 to 1000000

# Optional matplotlib for visualization
try:
    import matplotlib.pyplot as plt
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("⚠️  matplotlib not available - visualization disabled")
    print("💡 Install matplotlib with: pip install matplotlib")


def is_perfect_square(n):
    """Checks if a number is a perfect square"""
    if n < 0:
        return False
    root = int(math.sqrt(n))
    return root * root == n


def is_fibonacci_number(n):
    """Checks if a number is a Fibonacci number"""
    if n < 0:
        return False
    # A number n is a Fibonacci number if 5*n² + 4 or 5*n² - 4 is a perfect square
    return is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)


def generate_fibonacci_sequence(start_value, count):
    """
    Generates a Fibonacci sequence with arbitrarily large numbers
    
    Args:
        start_value: Starting value (must be a Fibonacci number)
        count: Number of numbers to generate
    
    Returns:
        List of Fibonacci numbers
    """
    sequence = []
    
    # Use Decimal for precise calculations
    if isinstance(start_value, (int, float)):
        current = Decimal(str(start_value))
        prev = Decimal('0')
    else:
        current = start_value
        prev = Decimal('0')
    
    # Find the position of the starting value in the Fibonacci sequence
    if start_value == 1:
        # Standard Fibonacci sequence starting with 1
        sequence = [Decimal('1')]
        prev = Decimal('0')
        current = Decimal('1')
    else:
        # Custom starting value
        sequence = [current]
        # Calculate the previous value in the Fibonacci sequence
        if start_value == 2:
            prev = Decimal('1')
        elif start_value == 3:
            prev = Decimal('2')
            current = Decimal('3')
        else:
            # For larger starting values, we use an iterative method
            # to find the previous value
            temp_prev = Decimal('0')
            temp_current = Decimal('1')
            while temp_current < current:
                temp_next = temp_prev + temp_current
                temp_prev = temp_current
                temp_current = temp_next
            prev = temp_prev
    
    # Generate the remaining numbers
    for i in range(1, count):
        next_val = prev + current
        sequence.append(next_val)
        prev = current
        current = next_val
    
    return sequence


def generate_fibonacci_iterative(start_value, count, output_callback=None):
    """
    Generates Fibonacci numbers iteratively and outputs them directly
    Uses minimal memory - only the last two numbers are kept
    
    Args:
        start_value: Starting value (must be a Fibonacci number)
        count: Number of numbers to generate
        output_callback: Optional callback function for output
    
    Returns:
        None - Numbers are output directly
    """
    # Use pure integer arithmetic for very large numbers
    if isinstance(start_value, (int, float)):
        current = int(start_value)
        prev = 0
    else:
        current = int(start_value)
        prev = 0
    
    # Find the position of the starting value in the Fibonacci sequence
    if start_value == 1:
        # Standard Fibonacci starting with 1
        current = 1
        prev = 0
    else:
        # Custom starting value
        current = start_value
        prev = 0
    
    # Generate the Fibonacci numbers
    for i in range(1, count + 1):
        if i == 1:
            # First number
            next_val = current
        else:
            # Calculate next Fibonacci number
            next_val = current + prev
            prev = current
            current = next_val
        
        # Output via callback or directly
        if output_callback:
            output_callback(i, next_val)
        else:
            # Direct output with progress display
            if i <= 10 or i > count - 5 or i % 1000 == 0:
                formatted_num = format_large_number(next_val)
                if i % 1000 == 0:
                    print(f"🔄 Progress: {i:,} / {count:,} numbers calculated...")
                print(f"{i:8d}. {formatted_num}")
                # Flush output for immediate display
                sys.stdout.flush()


def calculate_sum_and_average(sequence):
    """
    Calculates sum and average of a Fibonacci sequence with precise arithmetic
    
    Args:
        sequence: List of Fibonacci numbers
    
    Returns:
        Tuple (sum, average)
    """
    if not sequence:
        return Decimal('0'), Decimal('0')
    
    # Convert all numbers to Decimal for precise calculations
    decimal_sequence = [Decimal(str(num)) if not isinstance(num, Decimal) else num for num in sequence]
    
    total = sum(decimal_sequence)
    average = total / len(decimal_sequence)
    
    return total, average


def format_large_number(number):
    """
    Formats an arbitrarily large number with thousand separators
    
    Args:
        number: The number to format (int, float or Decimal)
    
    Returns:
        Formatted number as string
    """
    if isinstance(number, Decimal):
        # Convert Decimal to string and remove unnecessary zeros
        num_str = str(number).rstrip('0').rstrip('.')
    else:
        num_str = str(int(number))
    
    # Add thousand separators
    if len(num_str) > 3:
        formatted = ""
        for i, digit in enumerate(reversed(num_str)):
            if i > 0 and i % 3 == 0:
                formatted = "." + formatted
            formatted = digit + formatted
        return formatted
    else:
        return num_str


def validate_input(prompt, allow_fibonacci_check=True):
    """
    Validates user input
    
    Args:
        prompt: Input prompt
        allow_fibonacci_check: Whether Fibonacci number validation should be enabled
    
    Returns:
        Validated integer
    """
    while True:
        try:
            user_input = input(prompt).strip()
            if not user_input:
                print("❌ Please enter a valid number.")
                continue
            
            # Remove thousand separators for validation
            user_input = user_input.replace('.', '')
            
            number = int(user_input)
            
            if number <= 0:
                print("❌ Please enter a positive number.")
                continue
            
            if allow_fibonacci_check:
                if not is_fibonacci_number(number):
                    print(f"❌ {number} is not a valid Fibonacci number.")
                    print("   Fibonacci numbers are: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...")
                    continue
            
            return number
        except ValueError:
            print("❌ Please enter a valid integer.")


def get_output_preference():
    """
    Asks the user for output preference
    
    Returns:
        Tuple (output_type, file_path)
    """
    while True:
        print("\n📤 Where should the output be?")
        print("1. Command Line (Terminal)")
        print("2. File")
        
        choice = input("Choose an option (1-2): ").strip()
        
        if choice == "1":
            return "console", None
        elif choice == "2":
            file_path = get_file_path()
            return "file", file_path
        else:
            print("❌ Please choose 1 or 2.")


def get_file_path():
    """
    Asks for file path and name
    
    Returns:
        Complete file path
    """
    print("\n📁 Configure file output:")
    
    # Ask for path
    while True:
        path = input("Path (Enter for current directory): ").strip()
        if not path:
            path = "."
        
        if os.path.exists(path) and os.path.isdir(path):
            break
        else:
            print(f"❌ Path '{path}' does not exist or is not a directory.")
            create_dir = input("Create directory? (y/n): ").strip().lower()
            if create_dir in ['j', 'ja', 'y', 'yes']:
                try:
                    os.makedirs(path, exist_ok=True)
                    break
                except Exception as e:
                    print(f"❌ Error creating directory: {e}")
    
    # Ask for filename
    filename = input("Filename (Enter for automatic name): ").strip()
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"fibonacci_{timestamp}.txt"
    
    # Ensure file has .txt extension
    if not filename.endswith('.txt'):
        filename += '.txt'
    
    return os.path.join(path, filename)


def display_menu():
    """Displays the main menu"""
    print("\n" + "="*60)
    print("🔢 ADVANCED FIBONACCI CALCULATION APPLICATION")
    print("="*60)
    print("1. Standard Fibonacci Calculation")
    print("2. Extended Calculation Modes")
    print("3. Fibonacci Analysis")
    print("4. Visualization")
    print("5. Export Functions")
    print("6. Interactive Explorer")
    print("7. Exit")
    print("="*60)


def main():
    """Main function of the application"""
    import argparse
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Advanced Fibonacci calculation application",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python fibosuite.py --standard --count 100
  python fibosuite.py --custom --start 8 --count 50
  python fibosuite.py --export json --count 1000
  python fibosuite.py --analyze --count 500
        """
    )
    
    # Add command line options
    parser.add_argument('--standard', action='store_true', 
                       help='Calculate standard Fibonacci sequence')
    parser.add_argument('--custom', action='store_true',
                       help='Calculate Fibonacci sequence with custom start value')
    parser.add_argument('--start', type=int, default=1,
                       help='Starting value for custom Fibonacci sequence (default: 1)')
    parser.add_argument('--count', type=int, default=10,
                       help='Number of Fibonacci numbers to calculate (default: 10)')
    parser.add_argument('--export', choices=['json', 'csv', 'latex', 'binary'],
                       help='Export sequence to specified format')
    parser.add_argument('--analyze', action='store_true',
                       help='Analyze Fibonacci sequence properties')
    parser.add_argument('--output', type=str,
                       help='Output file path for export')
    parser.add_argument('--interactive', action='store_true',
                       help='Run in interactive mode (default)')
    
    args = parser.parse_args()
    
    # If no arguments provided, run interactive mode
    if len(sys.argv) == 1:
        run_interactive_mode()
        return
    
    # Handle command line mode
    try:
        if args.standard:
            handle_cli_standard_fibonacci(args.count)
        elif args.custom:
            handle_cli_custom_fibonacci(args.start, args.count)
        elif args.analyze:
            handle_cli_analyze_fibonacci(args.count)
        elif args.export:
            handle_cli_export_fibonacci(args.count, args.export, args.output)
        else:
            print("🔢 Welcome to the advanced Fibonacci calculation application!")
            print("💡 Use --help for command line options or run without arguments for interactive mode.")
            run_interactive_mode()
    
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")


def run_interactive_mode():
    """Runs the application in interactive mode"""
    print("🔢 Welcome to the advanced Fibonacci calculation application!")
    print("💡 This application supports arbitrarily large numbers with precise arithmetic.")
    print("🚀 New features: Analysis, visualization, export, extended modes")
    
    while True:
        display_menu()
        
        choice = input("Choose an option (1-7): ").strip()
        
        if choice == "1":
            handle_fibonacci_sequence()
        elif choice == "2":
            handle_extended_calculation_modes()
        elif choice == "3":
            handle_fibonacci_analysis()
        elif choice == "4":
            handle_visualization()
        elif choice == "5":
            handle_export_menu()
        elif choice == "6":
            handle_interactive_explorer()
        elif choice == "7":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Please choose a valid option (1-7).")


def handle_cli_standard_fibonacci(count):
    """Handles standard Fibonacci calculation from command line"""
    print("\n🔢 Standard Fibonacci sequence (starting with 1)")
    print(f"📊 Calculating {count} numbers...")
    
    try:
        sequence = generate_fibonacci_sequence(1, count)
        total, average = calculate_sum_and_average(sequence)
        
        print("="*60)
        print("🔢 FIBONACCI SEQUENCE (starting with 1)")
        print(f"📊 Count: {count}")
        print(f"📅 Calculated on: {datetime.now().strftime('%d.%m.%Y at %H:%M:%S')}")
        print("="*60)
        
        # Show the first 10 numbers
        for i, num in enumerate(sequence[:10], 1):
            formatted_num = format_large_number(num)
            print(f"{i:3d}. {formatted_num}")
        
        if len(sequence) > 10:
            print("...")
            # Show the last 5 numbers
            for i, num in enumerate(sequence[-5:], len(sequence)-4):
                formatted_num = format_large_number(num)
                print(f"{i:3d}. {formatted_num}")
        
        print("="*60)
        print(f"📈 Sum: {format_large_number(total)}")
        print(f"📊 Average: {format_large_number(average)}")
        
    except Exception as e:
        print(f"❌ Error during calculation: {e}")


def handle_cli_custom_fibonacci(start_value, count):
    """Handles custom Fibonacci calculation from command line"""
    print(f"\n🔢 Custom Fibonacci sequence (starting with {start_value})")
    print(f"📊 Calculating {count} numbers...")
    
    try:
        sequence = generate_fibonacci_sequence(start_value, count)
        total, average = calculate_sum_and_average(sequence)
        
        print("="*60)
        print(f"🔢 FIBONACCI SEQUENCE (starting with {start_value})")
        print(f"📊 Count: {count}")
        print(f"📅 Calculated on: {datetime.now().strftime('%d.%m.%Y at %H:%M:%S')}")
        print("="*60)
        
        # Show the first 10 numbers
        for i, num in enumerate(sequence[:10], 1):
            formatted_num = format_large_number(num)
            print(f"{i:3d}. {formatted_num}")
        
        if len(sequence) > 10:
            print("...")
            # Show the last 5 numbers
            for i, num in enumerate(sequence[-5:], len(sequence)-4):
                formatted_num = format_large_number(num)
                print(f"{i:3d}. {formatted_num}")
        
        print("="*60)
        print(f"📈 Sum: {format_large_number(total)}")
        print(f"📊 Average: {format_large_number(average)}")
        
    except Exception as e:
        print(f"❌ Error during calculation: {e}")


def handle_cli_analyze_fibonacci(count):
    """Handles Fibonacci analysis from command line"""
    print("\n🔬 FIBONACCI ANALYSIS")
    print(f"📊 Analyzing {count} numbers...")
    
    try:
        sequence = generate_fibonacci_sequence(1, count)
        analysis = analyze_fibonacci_sequence(sequence)
        display_fibonacci_analysis(analysis)
        
    except Exception as e:
        print(f"❌ Error during analysis: {e}")


def handle_cli_export_fibonacci(count, export_format, output_file=None):
    """Handles Fibonacci export from command line"""
    print("\n📤 FIBONACCI EXPORT")
    print(f"📊 Exporting {count} numbers in {export_format.upper()} format...")
    
    try:
        sequence = generate_fibonacci_sequence(1, count)
        analysis = analyze_fibonacci_sequence(sequence)
        
        if output_file is None:
            output_file = f"fibonacci_sequence_{count}_{export_format}"
        
        export_fibonacci_data(sequence, analysis, export_format, output_file)
        print(f"✅ Successfully exported to '{output_file}'")
        
    except Exception as e:
        print(f"❌ Error during export: {e}")


def handle_standard_fibonacci():
    """Handles standard Fibonacci calculation"""
    print("\n🔢 Standard Fibonacci sequence (starting with 1)")
    
    count = validate_input("How many Fibonacci numbers should be calculated? ", False)
    
    # Check if a large number was requested
    if count > 10000:
        print(f"\n⚠️  Large number ({count:,} numbers) detected.")
        print("💡 For better performance, the iterative method will be used.")
        print("📊 Numbers will be output directly (no memory overflow).")
        
        use_iterative = input("Use iterative method? (y/n): ").strip().lower()
        if use_iterative in ['j', 'ja', 'y', 'yes']:
            handle_iterative_fibonacci(1, count)
            return
    
    output_type, file_path = get_output_preference()
    
    print(f"\n🔄 Calculating {count} Fibonacci numbers...")
    
    try:
        sequence = generate_fibonacci_sequence(1, count)
        total, average = calculate_sum_and_average(sequence)
        
        output_lines = []
        output_lines.append("🔢 FIBONACCI SEQUENCE (starting with 1)")
        output_lines.append(f"📊 Count: {count}")
        output_lines.append(f"📅 Calculated on: {datetime.now().strftime('%d.%m.%Y at %H:%M:%S')}")
        output_lines.append("="*60)
        
        # Show the first 10 numbers
        for i, num in enumerate(sequence[:10], 1):
            formatted_num = format_large_number(num)
            output_lines.append(f"{i:3d}. {formatted_num}")
        
        if len(sequence) > 10:
            output_lines.append("...")
            # Show the last 5 numbers
            for i, num in enumerate(sequence[-5:], len(sequence)-4):
                formatted_num = format_large_number(num)
                output_lines.append(f"{i:3d}. {formatted_num}")
        
        output_lines.append("="*60)
        output_lines.append(f"📈 Sum: {format_large_number(total)}")
        output_lines.append(f"📊 Average: {format_large_number(average)}")
        
        if output_type == "console":
            for line in output_lines:
                print(line)
        else:
            with open(file_path, 'w', encoding='utf-8') as f:
                for line in output_lines:
                    f.write(line + '\n')
            print(f"✅ Results have been saved to '{file_path}'.")
    
    except Exception as e:
        print(f"❌ Error during calculation: {e}")


def handle_custom_fibonacci():
    """
    Handles Fibonacci calculation with custom starting value
    """
    print("\n" + "="*60)
    print("🔢 FIBONACCI SEQUENCE (custom starting value)")
    print("="*60)
    
    # Input of starting value
    while True:
        try:
            start_input = input("\n🎯 Enter starting value (must be a Fibonacci number): ").strip()
            start_value = int(start_input)
            if start_value <= 0:
                print("❌ Please enter a positive number!")
                continue
            
            # Check if it's a Fibonacci number
            if not is_fibonacci_number(start_value):
                print(f"❌ {start_value} is not a Fibonacci number!")
                print("💡 Fibonacci numbers: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid integer!")
    
    # Input of count
    while True:
        try:
            count_input = input("\n📊 How many more Fibonacci numbers should be calculated? (1-∞): ").strip()
            count = int(count_input)
            if count <= 0:
                print("❌ Please enter a positive number!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid integer!")
    
    # Choose output method
    print("\n📤 Choose output method:")
    print("1. Complete output (show all numbers)")
    print("2. Progress and digit count only (faster)")
    
    while True:
        try:
            output_choice = input("Choose (1 or 2): ").strip()
            if output_choice == "1":
                # Complete output
                if count > 10000:
                    print(f"\n⚠️  Warning: {count:,} numbers will be calculated!")
                    print("💡 Recommendation: Use option 2 for better performance")
                    confirm = input("Continue anyway? (y/n): ").strip().lower()
                    if confirm not in ['j', 'ja', 'y', 'yes']:
                        continue
                
                handle_iterative_fibonacci(start_value, count)
            elif output_choice == "2":
                # Progress only
                handle_progress_only_fibonacci(start_value, count)
            else:
                print("❌ Please choose 1 or 2!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid option!")
    
    # Output option
    print("\n📁 Choose output option:")
    print("1. Command Line output")
    print("2. Save to file")
    
    while True:
        try:
            output_choice = input("Choose (1 or 2): ").strip()
            if output_choice == "1":
                print("✅ Output will be on command line")
                break
            elif output_choice == "2":
                # File output
                default_filename = f"fibonacci_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                filename = input(f"📁 Filename (Enter for {default_filename}): ").strip()
                if not filename:
                    filename = default_filename
                
                print(f"💾 Output will be saved to file: {filename}")
                break
            else:
                print("❌ Please choose 1 or 2!")
                continue
        except ValueError:
            print("❌ Please enter a valid option!")


def handle_iterative_fibonacci(start_value, count):
    """
    Handles iterative Fibonacci calculation for large amounts
    Uses minimal memory and outputs directly
    """
    print(f"\n🔄 Calculating {count:,} Fibonacci numbers starting with {start_value}...")
    print("💾 Uses iterative method (minimal memory usage)")
    print("📊 Numbers are output directly...")
    print("="*60)
    
    start_time = datetime.now()
    
    try:
        # Use direct output without callback for live display
        generate_fibonacci_iterative(start_value, count)
        
        end_time = datetime.now()
        duration = end_time - start_time
        
        print("="*60)
        print("✅ Calculation completed!")
        print(f"⏱️  Calculation time: {duration}")
        print(f"📊 {count:,} Fibonacci numbers were calculated")
        
    except KeyboardInterrupt:
        print("\n⚠️  Calculation aborted by user.")
    except Exception as e:
        print(f"\n❌ Error during calculation: {e}")


def generate_fibonacci_progress_only(start_value, count):
    """
    Generates Fibonacci numbers and shows only progress and digit count
    Uses minimal memory - only the last two numbers are kept
    
    Args:
        start_value: Starting value (must be a Fibonacci number)
        count: Number of numbers to generate
    """
    # Use pure integer arithmetic for very large numbers
    if isinstance(start_value, (int, float)):
        current = int(start_value)
        prev = 0
    else:
        current = int(start_value)
        prev = 0
    
    # Find the position of the starting value in the Fibonacci sequence
    if start_value == 1:
        # Start directly with 1
        pass
    else:
        # Find the position of the starting value
        temp_prev = 0
        temp_current = 1
        position = 1
        while temp_current < start_value:
            temp_prev, temp_current = temp_current, temp_prev + temp_current
            position += 1
        current = temp_current
        prev = temp_prev
    
    print(f"🚀 Starting calculation: {count:,} Fibonacci numbers")
    print("📊 Showing only progress and digit count...")
    print("="*50)
    
    # Calculate and show progress
    for i in range(1, count + 1):
        # Calculate next Fibonacci number
        next_fib = prev + current
        prev, current = current, next_fib
        
        # Show progress every 1000 numbers or for each number if less than 1000
        if i % 1000 == 0 or i <= 10 or i > count - 5:
            # Calculate number of digits
            digits = len(str(current))
            progress = f"{i:,}/{count:,}"
            print(f"{progress} - {digits} digits")
        elif i == 11:
            print("...")
    
    print("="*50)
    print(f"✅ Calculation completed: {count:,} Fibonacci numbers")
    print(f"📏 Last number has {len(str(current))} digits")


def handle_progress_only_fibonacci(start_value, count):
    """
    Handles Fibonacci calculation with progress display only
    """
    print(f"\n🔄 Calculating {count:,} Fibonacci numbers starting with {start_value}...")
    print("💾 Uses iterative method (minimal memory usage)")
    print("📊 Showing only progress and digit count...")
    print("="*60)
    
    start_time = datetime.now()
    
    try:
        generate_fibonacci_progress_only(start_value, count)
        
        end_time = datetime.now()
        duration = end_time - start_time
        
        print("="*60)
        print("✅ Calculation completed!")
        print(f"⏱️  Calculation time: {duration}")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Calculation aborted by user!")
    except Exception as e:
        print(f"\n❌ Error during calculation: {e}")


def handle_fibonacci_sequence():
    """
    Handles Fibonacci calculation starting with 1
    """
    print("\n" + "="*60)
    print("🔢 FIBONACCI SEQUENCE (starting with 1)")
    print("="*60)
    
    # Input of count
    while True:
        try:
            count_input = input("\n📊 How many Fibonacci numbers should be calculated? (1-∞): ").strip()
            count = int(count_input)
            if count <= 0:
                print("❌ Please enter a positive number!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid integer!")
    
    # Choose output method
    print("\n📤 Choose output method:")
    print("1. Complete output (show all numbers)")
    print("2. Progress and digit count only (faster)")
    
    while True:
        try:
            output_choice = input("Choose (1 or 2): ").strip()
            if output_choice == "1":
                # Complete output
                if count > 10000:
                    print(f"\n⚠️  Warning: {count:,} numbers will be calculated!")
                    print("💡 Recommendation: Use option 2 for better performance")
                    confirm = input("Continue anyway? (y/n): ").strip().lower()
                    if confirm not in ['j', 'ja', 'y', 'yes']:
                        continue
                
                handle_iterative_fibonacci(1, count)
            elif output_choice == "2":
                # Progress only
                handle_progress_only_fibonacci(1, count)
            else:
                print("❌ Please choose 1 or 2!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid option!")
    
    # Output option
    print("\n📁 Choose output option:")
    print("1. Command Line output")
    print("2. Save to file")
    
    while True:
        try:
            output_choice = input("Choose (1 or 2): ").strip()
            if output_choice == "1":
                print("✅ Output will be on command line")
                break
            elif output_choice == "2":
                # File output
                default_filename = f"fibonacci_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                filename = input(f"📁 Filename (Enter for {default_filename}): ").strip()
                if not filename:
                    filename = default_filename
                
                print(f"💾 Output will be saved to file: {filename}")
                break
            else:
                print("❌ Please choose 1 or 2!")
                continue
        except ValueError:
            print("❌ Please enter a valid option!")


def analyze_fibonacci_sequence(sequence):
    """
    Analyzes a Fibonacci sequence and shows interesting mathematical properties
    
    Args:
        sequence: List of Fibonacci numbers
    
    Returns:
        dict: Analysis results
    """
    if len(sequence) < 2:
        return {"error": "At least 2 numbers required for analysis"}
    
    # For very large sequences (> 1000 numbers) we limit the analysis
    max_analysis_size = 1000
    if len(sequence) > max_analysis_size:
        print(f"⚠️  Analysis limited to first {max_analysis_size} numbers (sequence too large)")
        sequence = sequence[:max_analysis_size]
    
    analysis = {
        "basics": {},
        "golden_ratio": {},
        "prime_numbers": {},
        "digital_roots": {},
        "modulo_properties": {},
        "palindrome_properties": {},
        "growth": {}
    }
    
    # Basics
    analysis["basics"] = {
        "number_count": len(sequence),
        "largest_number": max(sequence),
        "smallest_number": min(sequence),
        "sum": sum(sequence),
        "average": sum(sequence) / len(sequence)
    }
    
    # Golden ratio
    if len(sequence) >= 3:
        ratios = []
        for i in range(1, len(sequence) - 1):
            if sequence[i] != 0:
                ratio = sequence[i+1] / sequence[i]
                ratios.append(ratio)
        
        if ratios:
            analysis["golden_ratio"] = {
                "last_ratio": ratios[-1],
                "average_ratio": sum(ratios) / len(ratios),
                "theoretical_golden_ratio": (1 + math.sqrt(5)) / 2,
                "deviation_from_golden_ratio": abs(float(ratios[-1]) - (1 + math.sqrt(5)) / 2)
            }
    
    # Prime number properties (only for smaller numbers)
    prime_count = 0
    prime_indices = []
    for i, num in enumerate(sequence):
        # Skip very large numbers in prime number check
        if num > 10**15:
            continue
        if is_prime(num):
            prime_count += 1
            prime_indices.append(i + 1)
    
    analysis["prime_numbers"] = {
        "prime_count": prime_count,
        "prime_indices": prime_indices,
        "prime_ratio": prime_count / len(sequence)
    }
    
    # Digital roots
    digital_roots = []
    for num in sequence:
        digital_roots.append(calculate_digital_root(num))
    
    analysis["digital_roots"] = {
        "digital_roots": digital_roots,
        "most_common_digital_root": max(set(digital_roots), key=digital_roots.count),
        "digital_root_cycle": find_digital_root_cycle(digital_roots)
    }
    
    # Modulo properties
    modulo_analysis = {}
    for modulo in [2, 3, 5, 7, 10]:
        remainders = [num % modulo for num in sequence]
        modulo_analysis[f"modulo_{modulo}"] = {
            "remainders": remainders,
            "cycle_length": find_modulo_cycle(remainders)
        }
    analysis["modulo_properties"] = modulo_analysis
    
    # Palindrome properties
    palindrome_count = 0
    palindrome_indices = []
    for i, num in enumerate(sequence):
        if is_palindrome(num):
            palindrome_count += 1
            palindrome_indices.append(i + 1)
    
    analysis["palindrome_properties"] = {
        "palindrome_count": palindrome_count,
        "palindrome_indices": palindrome_indices
    }
    
    # Growth
    if len(sequence) >= 2:
        growth_rates = []
        for i in range(1, len(sequence)):
            if sequence[i-1] != 0:
                growth_rate = sequence[i] / sequence[i-1]
                growth_rates.append(growth_rate)
        
        analysis["growth"] = {
            "average_growth_rate": sum(growth_rates) / len(growth_rates),
            "maximum_growth_rate": max(growth_rates),
            "minimum_growth_rate": min(growth_rates)
        }
    
    return analysis


def is_prime(n):
    """Checks if a number is prime (optimized for large numbers)"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # For very large numbers (> 10^15) we skip the prime number check
    if n > 10**15:
        return False
    
    # Optimized prime number check for smaller numbers
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def calculate_digital_root(n):
    """Calculates the digital root of a number"""
    while n >= 10:
        n = sum(int(digit) for digit in str(n))
    return n


def find_digital_root_cycle(digital_roots):
    """Finds the cycle of digital roots"""
    if len(digital_roots) < 10:
        return None
    
    # Search for a cycle
    for cycle_length in range(1, len(digital_roots) // 2):
        is_cycle = True
        for i in range(cycle_length, len(digital_roots)):
            if digital_roots[i] != digital_roots[i % cycle_length]:
                is_cycle = False
                break
        if is_cycle:
            return cycle_length
    return None


def find_modulo_cycle(remainders):
    """Finds the cycle of modulo remainders"""
    if len(remainders) < 10:
        return None
    
    # Search for a cycle
    for cycle_length in range(1, len(remainders) // 2):
        is_cycle = True
        for i in range(cycle_length, len(remainders)):
            if remainders[i] != remainders[i % cycle_length]:
                is_cycle = False
                break
        if is_cycle:
            return cycle_length
    return None


def is_palindrome(n):
    """Checks if a number is a palindrome"""
    num_str = str(n)
    return num_str == num_str[::-1]


def display_fibonacci_analysis(analysis):
    """Displays the Fibonacci analysis"""
    print("\n" + "="*60)
    print("🔬 FIBONACCI ANALYSIS")
    print("="*60)
    
    # Basics
    basics = analysis["basics"]
    print("📊 Basics:")
    print(f"   Number count: {basics['number_count']:,}")
    print(f"   Largest number: {basics['largest_number']:,}")
    print(f"   Sum: {basics['sum']:,}")
    print(f"   Average: {basics['average']:.2f}")
    
    # Golden ratio
    if "golden_ratio" in analysis and analysis["golden_ratio"]:
        gs = analysis["golden_ratio"]
        print("\n📐 Golden ratio:")
        print(f"   Last ratio: {gs['last_ratio']:.6f}")
        print(f"   Theoretical value: {gs['theoretical_golden_ratio']:.6f}")
        print(f"   Deviation: {gs['deviation_from_golden_ratio']:.6f}")
    
    # Prime numbers
    prime_numbers = analysis["prime_numbers"]
    print("\n🔢 Prime numbers:")
    print(f"   Prime number count: {prime_numbers['prime_count']}")
    print(f"   Prime number ratio: {prime_numbers['prime_ratio']:.2%}")
    if prime_numbers['prime_indices']:
        print(f"   Prime number indices: {prime_numbers['prime_indices'][:10]}{'...' if len(prime_numbers['prime_indices']) > 10 else ''}")
    
    # Digital roots
    dr = analysis["digital_roots"]
    print("\n🔢 Digital roots:")
    print(f"   Most common digital root: {dr['most_common_digital_root']}")
    if dr['digital_root_cycle']:
        print(f"   Cycle length: {dr['digital_root_cycle']}")
    
    # Modulo properties
    print("\n📊 Modulo properties:")
    for modulo, data in analysis["modulo_properties"].items():
        if data['cycle_length']:
            print(f"   {modulo}: Cycle length {data['cycle_length']}")
    
    # Palindrome properties
    palindrome = analysis["palindrome_properties"]
    print("\n🔄 Palindrome properties:")
    print(f"   Palindrome count: {palindrome['palindrome_count']}")
    if palindrome['palindrome_indices']:
        print(f"   Palindrome indices: {palindrome['palindrome_indices'][:10]}{'...' if len(palindrome['palindrome_indices']) > 10 else ''}")
    
    # Growth
    if "growth" in analysis and analysis["growth"]:
        growth = analysis["growth"]
        print("\n📈 Growth:")
        print(f"   Average growth rate: {growth['average_growth_rate']:.6f}")
        print(f"   Maximum growth rate: {growth['maximum_growth_rate']:.6f}")
        print(f"   Minimum growth rate: {growth['minimum_growth_rate']:.6f}")
    
    print("="*60)


def export_fibonacci_data(sequence, analysis=None, format_type="json", filename=None):
    """
    Exports Fibonacci data in various formats
    
    Args:
        sequence: List of Fibonacci numbers
        analysis: Optional - analysis results
        format_type: Export format ("json", "csv", "latex", "binary")
        filename: Optional - filename (without extension)
    
    Returns:
        str: Path to exported file
    """
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"fibonacci_export_{timestamp}"
    
    export_data = {
        "metadata": {
            "export_date": datetime.now().isoformat(),
            "number_count": len(sequence),
            "largest_number": max(sequence),
            "smallest_number": min(sequence)
        },
        "sequence": sequence,
        "analysis": analysis
    }
    
    if format_type == "json":
        return export_to_json(export_data, filename)
    elif format_type == "csv":
        return export_to_csv(sequence, filename)
    elif format_type == "latex":
        return export_to_latex(sequence, analysis, filename)
    elif format_type == "binary":
        return export_to_binary(sequence, filename)
    else:
        raise ValueError(f"Unknown format: {format_type}")


def export_to_json(data, filename):
    """Exports data as JSON"""
    class DecimalEncoder(json.JSONEncoder):
        def default(self, obj):
            if isinstance(obj, Decimal):
                return str(obj)
            return super().default(obj)
    
    filepath = f"{filename}.json"
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False, cls=DecimalEncoder)
    return filepath


def export_to_csv(sequence, filename):
    """Exports Fibonacci sequence as CSV"""
    filepath = f"{filename}.csv"
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Index', 'Fibonacci_Number', 'Digit_Count'])
        for i, num in enumerate(sequence, 1):
            writer.writerow([i, num, len(str(num))])
    return filepath


def export_to_latex(sequence, analysis, filename):
    """Exports data as LaTeX document"""
    filepath = f"{filename}.tex"
    
    latex_content = f"""\\documentclass{{article}}
\\usepackage{{amsmath}}
\\usepackage{{longtable}}
\\usepackage{{geometry}}
\\geometry{{a4paper, margin=2cm}}

\\title{{Fibonacci Sequence Analysis}}
\\author{{Fibonacci Calculation Application}}
\\date{{\\today}}

\\begin{{document}}

\\maketitle

\\section{{Basics}}
The Fibonacci sequence contains {len(sequence)} numbers.
The largest number has {len(str(max(sequence)))} digits.

\\section{{Fibonacci Numbers}}
\\begin{{longtable}}{{r|r|r}}
\\hline
Index & Fibonacci Number & Digits \\\\
\\hline
"""
    
    # Add the first 20 and last 5 numbers
    for i, num in enumerate(sequence[:20], 1):
        latex_content += f"{i} & {num} & {len(str(num))} \\\\\n"
    
    if len(sequence) > 20:
        latex_content += "\\hline\n... & ... & ... \\\\\n"
        for i, num in enumerate(sequence[-5:], len(sequence)-4):
            latex_content += f"{i} & {num} & {len(str(num))} \\\\\n"
    
    latex_content += """\\hline
\\end{longtable}

\\section{{Mathematical Properties}}
"""
    
    if analysis:
        # Golden ratio
        if "golden_ratio" in analysis and analysis["golden_ratio"]:
            gs = analysis["golden_ratio"]
            latex_content += f"""
\\subsection{{Golden Ratio}}
The ratio between consecutive Fibonacci numbers approaches the golden ratio:
\\[\\phi = \\frac{{1 + \\sqrt{{5}}}}{{2}} \\approx {gs['theoretical_golden_ratio']:.6f}\\]
The last calculated ratio is: {gs['last_ratio']:.6f}
"""
        
        # Prime numbers
        prime_numbers = analysis["prime_numbers"]
        latex_content += f"""
\\subsection{{Prime Numbers}}
The sequence contains {prime_numbers['prime_count']} prime numbers.
Prime number ratio: {prime_numbers['prime_ratio']:.2%}
"""
    
    latex_content += """
\\end{document}
"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(latex_content)
    
    return filepath


def export_to_binary(sequence, filename):
    """Exports Fibonacci numbers as binary data"""
    filepath = f"{filename}.bin"
    
    # Convert numbers to bytes
    with open(filepath, 'wb') as f:
        # Write number count
        f.write(len(sequence).to_bytes(8, byteorder='big'))
        
        # Write each number as variable-length encoding
        for num in sequence:
            num_str = str(num)
            # Write number length
            f.write(len(num_str).to_bytes(4, byteorder='big'))
            # Write the number as string
            f.write(num_str.encode('utf-8'))
    
    return filepath


def handle_export_functions(sequence, analysis=None):
    """Handles export functions"""
    print("\n" + "="*60)
    print("📤 EXPORT FUNCTIONS")
    print("="*60)
    
    print("Available export formats:")
    print("1. JSON (complete data with analysis)")
    print("2. CSV (Fibonacci numbers with indices)")
    print("3. LaTeX (mathematical document)")
    print("4. Binary (compact binary data)")
    
    while True:
        try:
            format_choice = input("\nChoose a format (1-4): ").strip()
            if format_choice == "1":
                format_type = "json"
                break
            elif format_choice == "2":
                format_type = "csv"
                break
            elif format_choice == "3":
                format_type = "latex"
                break
            elif format_choice == "4":
                format_type = "binary"
                break
            else:
                print("❌ Please choose 1-4!")
                continue
        except ValueError:
            print("❌ Please enter a valid option!")
    
    # Filename
    default_filename = f"fibonacci_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    filename = input(f"Filename (Enter for {default_filename}): ").strip()
    if not filename:
        filename = default_filename
    
    try:
        filepath = export_fibonacci_data(sequence, analysis, format_type, filename)
        print(f"✅ Export successful: {filepath}")
        
        # Show file size
        file_size = os.path.getsize(filepath)
        print(f"📁 File size: {file_size:,} bytes")
        
    except Exception as e:
        print(f"❌ Error during export: {e}")


def visualize_fibonacci_properties(sequence, analysis=None):
    """
    Creates visualizations of Fibonacci properties
    
    Args:
        sequence: List of Fibonacci numbers
        analysis: Optional - analysis results
    """
    if not MATPLOTLIB_AVAILABLE:
        print("\n❌ Visualization not available!")
        print("💡 Install matplotlib with: pip install matplotlib")
        print("📊 Alternatively, you can use the analysis functions.")
        return
    
    print("\n" + "="*60)
    print("📊 FIBONACCI VISUALIZATION")
    print("="*60)
    
    print("Available visualizations:")
    print("1. Growth rate graph")
    print("2. Digit count evolution")
    print("3. Modulo patterns")
    print("4. Digital roots cycle")
    print("5. Golden ratio convergence")
    print("6. All visualizations")
    
    while True:
        try:
            viz_choice = input("\nChoose a visualization (1-6): ").strip()
            if viz_choice in ["1", "2", "3", "4", "5", "6"]:
                break
            else:
                print("❌ Please choose 1-6!")
                continue
        except ValueError:
            print("❌ Please enter a valid option!")
    
    try:
        if viz_choice == "1" or viz_choice == "6":
            plot_growth_rate(sequence)
        if viz_choice == "2" or viz_choice == "6":
            plot_digit_count(sequence)
        if viz_choice == "3" or viz_choice == "6":
            plot_modulo_patterns(sequence)
        if viz_choice == "4" or viz_choice == "6":
            plot_digital_roots(sequence)
        if viz_choice == "5" or viz_choice == "6":
            plot_golden_ratio_convergence(sequence)
        
        print("✅ Visualizations created!")
        print("📁 Graphics have been saved as PNG files.")
        
    except Exception as e:
        print(f"❌ Error during visualization: {e}")
        print("💡 Make sure matplotlib is installed: pip install matplotlib")


def plot_growth_rate(sequence):
    """Plots the growth rate of Fibonacci numbers"""
    if not MATPLOTLIB_AVAILABLE:
        return
    
    if len(sequence) < 2:
        return
    
    growth_rates = []
    indices = []
    
    for i in range(1, len(sequence)):
        if sequence[i-1] != 0:
            growth_rate = float(sequence[i] / sequence[i-1])
            growth_rates.append(growth_rate)
            indices.append(i)
    
    plt.figure(figsize=(12, 6))
    plt.plot(indices, growth_rates, 'b-', alpha=0.7, linewidth=1)
    plt.axhline(y=(1 + math.sqrt(5)) / 2, color='r', linestyle='--', 
                label=f'Golden Ratio ({(1 + math.sqrt(5)) / 2:.6f})')
    plt.xlabel('Fibonacci Index')
    plt.ylabel('Growth Rate')
    plt.title('Fibonacci Growth Rate')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('fibonacci_growth_rate.png', dpi=300, bbox_inches='tight')
    plt.close()


def plot_digit_count(sequence):
    """Plots the evolution of digit count"""
    if not MATPLOTLIB_AVAILABLE:
        return
    
    digit_counts = [len(str(int(num))) for num in sequence]
    indices = list(range(1, len(sequence) + 1))
    
    plt.figure(figsize=(12, 6))
    plt.plot(indices, digit_counts, 'g-', alpha=0.7, linewidth=1)
    plt.xlabel('Fibonacci Index')
    plt.ylabel('Digit Count')
    plt.title('Evolution of Digit Count')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('fibonacci_digit_count.png', dpi=300, bbox_inches='tight')
    plt.close()


def plot_modulo_patterns(sequence):
    """Plots modulo patterns for various moduli"""
    if not MATPLOTLIB_AVAILABLE:
        return
    
    moduli = [2, 3, 5, 7, 10]
    fig, axes = plt.subplots(len(moduli), 1, figsize=(12, 10))
    
    for i, modulo in enumerate(moduli):
        remainders = [int(num) % modulo for num in sequence]
        axes[i].plot(range(1, len(sequence) + 1), remainders, 'o-', 
                    markersize=2, alpha=0.7)
        axes[i].set_ylabel(f'Mod {modulo}')
        axes[i].set_ylim(-0.5, modulo - 0.5)
        axes[i].grid(True, alpha=0.3)
    
    axes[-1].set_xlabel('Fibonacci Index')
    plt.suptitle('Modulo Patterns of Fibonacci Numbers')
    plt.tight_layout()
    plt.savefig('fibonacci_modulo_patterns.png', dpi=300, bbox_inches='tight')
    plt.close()


def plot_digital_roots(sequence):
    """Plots the digital roots"""
    if not MATPLOTLIB_AVAILABLE:
        return
    
    digital_roots = [calculate_digital_root(int(num)) for num in sequence]
    
    plt.figure(figsize=(12, 6))
    plt.plot(range(1, len(sequence) + 1), digital_roots, 'mo-', 
            markersize=3, alpha=0.7)
    plt.xlabel('Fibonacci Index')
    plt.ylabel('Digital Root')
    plt.title('Digital Roots of Fibonacci Numbers')
    plt.ylim(0, 10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('fibonacci_digital_roots.png', dpi=300, bbox_inches='tight')
    plt.close()


def plot_golden_ratio_convergence(sequence):
    """Plots the convergence to the golden ratio"""
    if not MATPLOTLIB_AVAILABLE:
        return
    
    if len(sequence) < 3:
        return
    
    ratios = []
    indices = []
    
    for i in range(1, len(sequence) - 1):
        if sequence[i] != 0:
            ratio = float(sequence[i+1] / sequence[i])
            ratios.append(ratio)
            indices.append(i + 1)
    
    golden_ratio = (1 + math.sqrt(5)) / 2
    errors = [abs(ratio - golden_ratio) for ratio in ratios]
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    
    # Ratios
    ax1.plot(indices, ratios, 'b-', alpha=0.7, linewidth=1)
    ax1.axhline(y=golden_ratio, color='r', linestyle='--', 
                label=f'Golden Ratio ({golden_ratio:.6f})')
    ax1.set_ylabel('Ratio')
    ax1.set_title('Convergence to Golden Ratio')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Errors
    ax2.semilogy(indices, errors, 'r-', alpha=0.7, linewidth=1)
    ax2.set_xlabel('Fibonacci Index')
    ax2.set_ylabel('Absolute Error (log)')
    ax2.set_title('Convergence Error')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('fibonacci_golden_ratio.png', dpi=300, bbox_inches='tight')
    plt.close()


def create_fibonacci_spiral(sequence, max_points=100):
    """Creates a Fibonacci spiral (experimental)"""
    if not MATPLOTLIB_AVAILABLE:
        return
    
    if len(sequence) < 2:
        return
    
    # Use only the first max_points numbers
    points = min(len(sequence), max_points)
    
    # Create spiral coordinates based on Fibonacci numbers
    angles = np.linspace(0, 4 * np.pi, points)
    radii = [sequence[i] for i in range(points)]
    
    # Normalize radii for better display
    max_radius = max(radii)
    normalized_radii = [r / max_radius * 10 for r in radii]
    
    x = [normalized_radii[i] * np.cos(angles[i]) for i in range(points)]
    y = [normalized_radii[i] * np.sin(angles[i]) for i in range(points)]
    
    plt.figure(figsize=(10, 10))
    plt.plot(x, y, 'b-', alpha=0.7, linewidth=1)
    plt.plot(x, y, 'ro', markersize=2, alpha=0.5)
    plt.axis('equal')
    plt.title('Fibonacci Spiral (experimental)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('fibonacci_spiral.png', dpi=300, bbox_inches='tight')
    plt.close()


def calculate_tribonacci_sequence(count):
    """Calculates Tribonacci numbers: T(n) = T(n-1) + T(n-2) + T(n-3)"""
    if count <= 0:
        return []
    
    sequence = [0, 0, 1]  # Starting values for Tribonacci
    
    for i in range(3, count):
        next_trib = sequence[i-1] + sequence[i-2] + sequence[i-3]
        sequence.append(next_trib)
    
    return sequence[:count]


def calculate_lucas_sequence(count):
    """Calculates Lucas numbers: L(n) = L(n-1) + L(n-2), L(0)=2, L(1)=1"""
    if count <= 0:
        return []
    
    sequence = [2, 1]  # Starting values for Lucas
    
    for i in range(2, count):
        next_lucas = sequence[i-1] + sequence[i-2]
        sequence.append(next_lucas)
    
    return sequence[:count]


def calculate_generalized_fibonacci(a, b, count):
    """Calculates generalized Fibonacci sequence with starting values a, b"""
    if count <= 0:
        return []
    
    sequence = [a, b]
    
    for i in range(2, count):
        next_fib = sequence[i-1] + sequence[i-2]
        sequence.append(next_fib)
    
    return sequence


def calculate_negative_fibonacci(count):
    """Calculates negative Fibonacci numbers: F(-n) = (-1)^(n+1) * F(n)"""
    if count <= 0:
        return []
    
    sequence = []
    for i in range(1, count + 1):
        if i % 2 == 0:
            sequence.append(-fibonacci_matrix_power(i))
        else:
            sequence.append(fibonacci_matrix_power(i))
    
    return sequence


def fibonacci_matrix_power(n):
    """Calculates F(n) using matrix exponentiation (O(log n))"""
    if n <= 1:
        return n
    
    def matrix_multiply(a, b):
        return [
            [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]
        ]
    
    def matrix_power(matrix, power):
        if power == 0:
            return [[1, 0], [0, 1]]
        if power == 1:
            return matrix
        
        half = matrix_power(matrix, power // 2)
        squared = matrix_multiply(half, half)
        
        if power % 2 == 0:
            return squared
        else:
            return matrix_multiply(squared, matrix)
    
    # Fibonacci matrix: [[1, 1], [1, 0]]
    fib_matrix = [[1, 1], [1, 0]]
    result_matrix = matrix_power(fib_matrix, n - 1)
    
    return result_matrix[0][0]


def fibonacci_binet_approximation(n):
    """Calculates F(n) using Binet's formula (approximation for large n)"""
    phi = (1 + math.sqrt(5)) / 2
    psi = (1 - math.sqrt(5)) / 2
    
    # Binet's formula: F(n) = (φ^n - ψ^n) / √5
    approximation = (phi**n - psi**n) / math.sqrt(5)
    return round(approximation)


def fibonacci_fast_doubling(n):
    """Calculates F(n) using Fast Doubling Method"""
    def fast_doubling(k):
        if k == 0:
            return (0, 1)
        if k == 1:
            return (1, 1)
        
        a, b = fast_doubling(k // 2)
        c = a * (2 * b - a)
        d = a * a + b * b
        
        if k % 2 == 0:
            return (c, d)
        else:
            return (d, c + d)
    
    return fast_doubling(n)[0]


def handle_extended_calculation_modes():
    """Handles extended calculation modes"""
    print("\n" + "="*60)
    print("🔢 EXTENDED CALCULATION MODES")
    print("="*60)
    
    print("Available modes:")
    print("1. Tribonacci numbers")
    print("2. Lucas numbers")
    print("3. Generalized Fibonacci sequence")
    print("4. Negative Fibonacci numbers")
    print("5. Optimized algorithms")
    
    while True:
        try:
            mode_choice = input("\nChoose a mode (1-5): ").strip()
            if mode_choice == "1":
                handle_tribonacci_calculation()
            elif mode_choice == "2":
                handle_lucas_calculation()
            elif mode_choice == "3":
                handle_generalized_fibonacci_calculation()
            elif mode_choice == "4":
                handle_negative_fibonacci_calculation()
            elif mode_choice == "5":
                handle_optimized_algorithms()
            else:
                print("❌ Please choose 1-5!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid option!")


def handle_tribonacci_calculation():
    """Handles Tribonacci calculation"""
    print("\n🔢 TRIBONACCI NUMBERS")
    print("T(n) = T(n-1) + T(n-2) + T(n-3)")
    print("Starting values: T(0)=0, T(1)=0, T(2)=1")
    
    count = int(input("Number of Tribonacci numbers: "))
    sequence = calculate_tribonacci_sequence(count)
    
    print(f"\nTribonacci sequence ({count} numbers):")
    for i, num in enumerate(sequence):
        print(f"T({i}) = {num}")
    
    # Optional analysis for large sequences
    if count > 100:
        print(f"\n⚠️  Analysis skipped (sequence too large: {count} numbers)")
        print("💡 Tip: Use smaller numbers for complete analysis")
    else:
        # Analysis
        analysis = analyze_fibonacci_sequence(sequence)
        display_fibonacci_analysis(analysis)


def handle_lucas_calculation():
    """Handles Lucas calculation"""
    print("\n🔢 LUCAS NUMBERS")
    print("L(n) = L(n-1) + L(n-2)")
    print("Starting values: L(0)=2, L(1)=1")
    
    count = int(input("Number of Lucas numbers: "))
    sequence = calculate_lucas_sequence(count)
    
    print(f"\nLucas sequence ({count} numbers):")
    for i, num in enumerate(sequence):
        print(f"L({i}) = {num}")
    
    # Analysis
    analysis = analyze_fibonacci_sequence(sequence)
    display_fibonacci_analysis(analysis)


def handle_generalized_fibonacci_calculation():
    """Handles generalized Fibonacci calculation"""
    print("\n🔢 GENERALIZED FIBONACCI SEQUENCE")
    print("F(n) = F(n-1) + F(n-2)")
    
    a = int(input("Starting value F(0): "))
    b = int(input("Starting value F(1): "))
    count = int(input("Number of numbers: "))
    
    sequence = calculate_generalized_fibonacci(a, b, count)
    
    print(f"\nGeneralized Fibonacci sequence ({count} numbers):")
    print(f"Starting values: F(0)={a}, F(1)={b}")
    for i, num in enumerate(sequence):
        print(f"F({i}) = {num}")
    
    # Analysis
    analysis = analyze_fibonacci_sequence(sequence)
    display_fibonacci_analysis(analysis)


def handle_negative_fibonacci_calculation():
    """Handles negative Fibonacci calculation"""
    print("\n🔢 NEGATIVE FIBONACCI NUMBERS")
    print("F(-n) = (-1)^(n+1) * F(n)")
    
    count = int(input("Number of negative Fibonacci numbers: "))
    sequence = calculate_negative_fibonacci(count)
    
    print(f"\nNegative Fibonacci sequence ({count} numbers):")
    for i, num in enumerate(sequence):
        print(f"F({-(i+1)}) = {num}")
    
    # Analysis
    analysis = analyze_fibonacci_sequence(sequence)
    display_fibonacci_analysis(analysis)


def handle_optimized_algorithms():
    """Handles optimized algorithms"""
    print("\n⚡ OPTIMIZED ALGORITHMS")
    
    n = int(input("Calculate F(n) for n = "))
    
    print(f"\nComparison of different algorithms for F({n}):")
    
    # Standard iteration
    start_time = datetime.now()
    standard_result = generate_fibonacci_sequence(1, n)[-1] if n > 0 else 0
    standard_time = (datetime.now() - start_time).total_seconds()
    
    # Matrix exponentiation
    start_time = datetime.now()
    matrix_result = fibonacci_matrix_power(n)
    matrix_time = (datetime.now() - start_time).total_seconds()
    
    # Fast doubling
    start_time = datetime.now()
    doubling_result = fibonacci_fast_doubling(n)
    doubling_time = (datetime.now() - start_time).total_seconds()
    
    # Binet's formula (approximation)
    start_time = datetime.now()
    binet_result = fibonacci_binet_approximation(n)
    binet_time = (datetime.now() - start_time).total_seconds()
    
    print(f"Standard iteration: {standard_result} ({standard_time:.6f}s)")
    print(f"Matrix exponentiation: {matrix_result} ({matrix_time:.6f}s)")
    print(f"Fast doubling: {doubling_result} ({doubling_time:.6f}s)")
    print(f"Binet's formula: {binet_result} ({binet_time:.6f}s)")
    
    # Accuracy comparison
    if n <= 70:  # Binet's formula becomes inaccurate for large n
        print("\nAccuracy comparison (Standard as reference):")
        print(f"Matrix exponentiation: {'✅' if matrix_result == standard_result else '❌'}")
        print(f"Fast doubling: {'✅' if doubling_result == standard_result else '❌'}")
        print(f"Binet's formula: {'✅' if binet_result == standard_result else '❌'}")


def handle_fibonacci_analysis():
    """Handles Fibonacci analysis"""
    print("\n" + "="*60)
    print("🔬 FIBONACCI ANALYSIS")
    print("="*60)
    
    print("Choose an option:")
    print("1. Calculate new Fibonacci sequence and analyze")
    print("2. Analyze existing sequence")
    
    while True:
        try:
            analysis_choice = input("Choose (1 or 2): ").strip()
            if analysis_choice == "1":
                # Calculate new sequence
                count = int(input("Number of Fibonacci numbers: "))
                sequence = generate_fibonacci_sequence(1, count)
                analysis = analyze_fibonacci_sequence(sequence)
                display_fibonacci_analysis(analysis)
                break
            elif analysis_choice == "2":
                # Use existing sequence (if available)
                print("❌ This option is not yet implemented.")
                print("💡 Use option 1 for a new analysis.")
                break
            else:
                print("❌ Please choose 1 or 2!")
                continue
        except ValueError:
            print("❌ Please enter a valid option!")


def handle_visualization():
    """Handles visualization"""
    print("\n" + "="*60)
    print("📊 FIBONACCI VISUALIZATION")
    print("="*60)
    
    print("Choose an option:")
    print("1. Calculate new Fibonacci sequence and visualize")
    print("2. Visualize existing sequence")
    
    while True:
        try:
            viz_choice = input("Choose (1 or 2): ").strip()
            if viz_choice == "1":
                # Calculate new sequence
                count = int(input("Number of Fibonacci numbers: "))
                sequence = generate_fibonacci_sequence(1, count)
                visualize_fibonacci_properties(sequence)
                break
            elif viz_choice == "2":
                # Use existing sequence (if available)
                print("❌ This option is not yet implemented.")
                print("💡 Use option 1 for a new visualization.")
                break
            else:
                print("❌ Please choose 1 or 2!")
                continue
        except ValueError:
            print("❌ Bitte geben Sie eine gültige Option ein!")


def handle_export_menu():
    """Handles export menu"""
    print("\n" + "="*60)
    print("📤 EXPORT FUNCTIONS")
    print("="*60)
    
    print("Choose an option:")
    print("1. Calculate new Fibonacci sequence and export")
    print("2. Export existing sequence")
    
    while True:
        try:
            export_choice = input("Choose (1 or 2): ").strip()
            if export_choice == "1":
                # Calculate new sequence
                count = int(input("Number of Fibonacci numbers: "))
                sequence = generate_fibonacci_sequence(1, count)
                analysis = analyze_fibonacci_sequence(sequence)
                handle_export_functions(sequence, analysis)
                break
            elif export_choice == "2":
                # Use existing sequence (if available)
                print("❌ This option is not yet implemented.")
                print("💡 Use option 1 for a new export.")
                break
            else:
                print("❌ Please choose 1 or 2!")
                continue
        except ValueError:
            print("❌ Please enter a valid option!")


def handle_interactive_explorer():
    """Handles interactive Fibonacci explorer"""
    print("\n" + "="*60)
    print("🔍 INTERACTIVE FIBONACCI EXPLORER")
    print("="*60)
    
    print("Available functions:")
    print("1. Real-time Fibonacci calculation")
    print("2. Explore Fibonacci properties")
    print("3. Mathematical experiments")
    print("4. Performance tests")
    
    while True:
        try:
            explorer_choice = input("Choose a function (1-4): ").strip()
            if explorer_choice == "1":
                handle_realtime_fibonacci()
            elif explorer_choice == "2":
                handle_fibonacci_exploration()
            elif explorer_choice == "3":
                handle_mathematical_experiments()
            elif explorer_choice == "4":
                handle_performance_tests()
            else:
                print("❌ Please choose 1-4!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid option!")


def handle_realtime_fibonacci():
    """Handles real-time Fibonacci calculation"""
    print("\n🔄 REAL-TIME FIBONACCI CALCULATION")
    print("Calculating Fibonacci numbers in real-time...")
    
    count = int(input("Number of numbers: "))
    print(f"Calculating {count} Fibonacci numbers in real-time...")
    
    current = 1
    prev = 0
    
    for i in range(1, count + 1):
        next_fib = prev + current
        prev, current = current, next_fib
        
        # Show progress
        if i % 1000 == 0 or i <= 10 or i > count - 5:
            digits = len(str(current))
            print(f"F({i}) = {current} ({digits} digits)")
        elif i == 11:
            print("...")
    
    print("✅ Real-time calculation completed!")


def handle_fibonacci_exploration():
    """Handles Fibonacci properties exploration"""
    print("\n🔍 EXPLORE FIBONACCI PROPERTIES")
    
    print("Available properties:")
    print("1. Golden ratio")
    print("2. Prime number properties")
    print("3. Digital roots")
    print("4. Modulo patterns")
    
    choice = input("Choose a property (1-4): ").strip()
    
    if choice == "1":
        print("\n📐 GOLDEN RATIO")
        print("The ratio between consecutive Fibonacci numbers")
        print("approaches the golden ratio φ ≈ 1.618033988749...")
        
        count = int(input("Number of numbers for ratio analysis: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        print("\nRatios F(n+1)/F(n):")
        for i in range(1, min(count-1, 20)):
            if sequence[i] != 0:
                ratio = sequence[i+1] / sequence[i]
                print(f"F({i+1})/F({i}) = {ratio:.10f}")
        
        if count > 20:
            print("...")
            if sequence[count-1] != 0:
                ratio = sequence[count-1] / sequence[count-2]
                print(f"F({count})/F({count-1}) = {ratio:.10f}")
    
    elif choice == "2":
        print("\n🔢 PRIME NUMBER PROPERTIES")
        count = int(input("Number of Fibonacci numbers: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        prime_count = 0
        prime_indices = []
        for i, num in enumerate(sequence):
            if is_prime(num):
                prime_count += 1
                prime_indices.append(i + 1)
        
        print(f"Prime numbers in the first {count} Fibonacci numbers:")
        print(f"Count: {prime_count}")
        print(f"Indices: {prime_indices}")
    
    elif choice == "3":
        print("\n🔢 DIGITAL ROOTS")
        count = int(input("Number of Fibonacci numbers: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        digital_roots = [calculate_digital_root(num) for num in sequence]
        print(f"Digital roots of the first {count} Fibonacci numbers:")
        print(f"Sequence: {digital_roots[:20]}{'...' if count > 20 else ''}")
        
        # Find cycle
        cycle = find_digital_root_cycle(digital_roots)
        if cycle:
            print(f"Cycle length: {cycle}")
    
    elif choice == "4":
        print("\n📊 MODULO PATTERNS")
        count = int(input("Number of Fibonacci numbers: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        for modulo in [2, 3, 5, 7, 10]:
            remainders = [num % modulo for num in sequence]
            cycle = find_modulo_cycle(remainders)
            print(f"Modulo {modulo}: Cycle length = {cycle if cycle else 'unknown'}")


def handle_mathematical_experiments():
    """Handles mathematical experiments"""
    print("\n🧪 MATHEMATICAL EXPERIMENTS")
    
    print("Available experiments:")
    print("1. Fibonacci Sum Experiment")
    print("2. Fibonacci Square Experiment")
    print("3. Fibonacci Modulo Experiment")
    
    choice = input("Choose an experiment (1-3): ").strip()
    
    if choice == "1":
        print("\n🔢 FIBONACCI SUM EXPERIMENT")
        count = int(input("Number of Fibonacci numbers: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        # Calculate various sums
        total_sum = sum(sequence)
        even_sum = sum(num for num in sequence if num % 2 == 0)
        odd_sum = sum(num for num in sequence if num % 2 == 1)
        
        print(f"Total sum: {total_sum}")
        print(f"Sum of even numbers: {even_sum}")
        print(f"Sum of odd numbers: {odd_sum}")
        print(f"Even/odd ratio: {even_sum/odd_sum if odd_sum != 0 else 'N/A'}")
    
    elif choice == "2":
        print("\n🔢 FIBONACCI SQUARE EXPERIMENT")
        count = int(input("Number of Fibonacci numbers: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        # Square experiment: F(n)² = F(n-1)² + F(n+1)² - 2F(n-1)F(n+1)
        print("Verification of Fibonacci square identity:")
        for i in range(2, min(count-1, 10)):
            left = sequence[i] ** 2
            right = sequence[i-1] ** 2 + sequence[i+1] ** 2 - 2 * sequence[i-1] * sequence[i+1]
            print(f"F({i})² = {left}, Calculated = {right}, {'✅' if left == right else '❌'}")
    
    elif choice == "3":
        print("\n🔢 FIBONACCI MODULO EXPERIMENT")
        count = int(input("Number of Fibonacci numbers: "))
        sequence = generate_fibonacci_sequence(1, count)
        
        modulo = int(input("Modulo (e.g. 2, 3, 5, 7): "))
        remainders = [num % modulo for num in sequence]
        
        print(f"Modulo {modulo} pattern of the first {count} Fibonacci numbers:")
        print(f"Remainders: {remainders[:20]}{'...' if count > 20 else ''}")
        
        # Find cycle
        cycle = find_modulo_cycle(remainders)
        if cycle:
            print(f"Cycle length: {cycle}")


def handle_performance_tests():
    """Handles performance tests"""
    print("\n⚡ PERFORMANCE TESTS")
    
    print("Available tests:")
    print("1. Algorithm comparison")
    print("2. Memory usage test")
    print("3. Scalability test")
    
    choice = input("Choose a test (1-3): ").strip()
    
    if choice == "1":
        print("\n⚡ ALGORITHM COMPARISON")
        n = int(input("Calculate F(n) for n = "))
        
        print(f"Comparison of different algorithms for F({n}):")
        
        # Standard iteration
        start_time = datetime.now()
        standard_result = generate_fibonacci_sequence(1, n)[-1] if n > 0 else 0
        standard_time = (datetime.now() - start_time).total_seconds()
        
        # Matrix exponentiation
        start_time = datetime.now()
        matrix_result = fibonacci_matrix_power(n)
        matrix_time = (datetime.now() - start_time).total_seconds()
        
        print(f"Standard iteration: {standard_result} ({standard_time:.6f}s)")
        print(f"Matrix exponentiation: {matrix_result} ({matrix_time:.6f}s)")
        
        if n <= 70:
            print(f"Accuracy: {'✅' if standard_result == matrix_result else '❌'}")
    
    elif choice == "2":
        print("\n💾 MEMORY USAGE TEST")
        count = int(input("Number of Fibonacci numbers: "))
        
        import sys
        import gc
        
        # Measurement before calculation
        gc.collect()
        memory_before = sys.getsizeof([])
        
        sequence = generate_fibonacci_sequence(1, count)
        
        # Measurement after calculation
        memory_after = sys.getsizeof(sequence)
        memory_used = memory_after - memory_before
        
        print(f"Memory usage for {count} Fibonacci numbers:")
        print(f"Memory used: {memory_used:,} bytes")
        print(f"Memory per number: {memory_used/count:.2f} bytes")
    
    elif choice == "3":
        print("\n📈 SCALABILITY TEST")
        test_sizes = [100, 1000, 10000, 100000]
        
        print("Scalability of different algorithms:")
        print("Size   | Standard | Matrix  | Ratio")
        print("-" * 40)
        
        for size in test_sizes:
            # Standard
            start_time = datetime.now()
            generate_fibonacci_sequence(1, size)
            standard_time = (datetime.now() - start_time).total_seconds()
            
            # Matrix (only for small numbers)
            if size <= 1000:
                start_time = datetime.now()
                fibonacci_matrix_power(size)
                matrix_time = (datetime.now() - start_time).total_seconds()
                ratio = standard_time / matrix_time if matrix_time > 0 else float('inf')
                print(f"{size:6d} | {standard_time:8.4f}s | {matrix_time:6.4f}s | {ratio:8.2f}x")
            else:
                print(f"{size:6d} | {standard_time:8.4f}s |   N/A   |   N/A   ")


if __name__ == "__main__":
    main()
