#!/usr/bin/env python3
"""
Tests for Fibonacci functions
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fibosuite import (
    is_fibonacci_number,
    generate_fibonacci_sequence,
    calculate_sum_and_average,
    format_large_number
)


class TestFibonacciFunctions:
    """Test cases for Fibonacci functions"""
    
    def test_is_fibonacci_number(self):
        """Test Fibonacci number validation"""
        # Valid Fibonacci numbers
        assert is_fibonacci_number(1) == True
        assert is_fibonacci_number(2) == True
        assert is_fibonacci_number(3) == True
        assert is_fibonacci_number(5) == True
        assert is_fibonacci_number(8) == True
        assert is_fibonacci_number(13) == True
        assert is_fibonacci_number(21) == True
        
        # Invalid numbers
        assert is_fibonacci_number(4) == False
        assert is_fibonacci_number(6) == False
        assert is_fibonacci_number(7) == False
        assert is_fibonacci_number(9) == False
        assert is_fibonacci_number(10) == False
        
        # Edge cases
        assert is_fibonacci_number(0) == False
        assert is_fibonacci_number(-1) == False
    
    def test_generate_fibonacci_sequence(self):
        """Test Fibonacci sequence generation"""
        # Standard sequence starting with 1
        sequence = generate_fibonacci_sequence(1, 10)
        expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        assert sequence == expected
        
        # Custom start value
        sequence = generate_fibonacci_sequence(2, 5)
        expected = [2, 3, 5, 8, 13]
        assert sequence == expected
    
    def test_calculate_sum_and_average(self):
        """Test sum and average calculation"""
        sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        total, average = calculate_sum_and_average(sequence)
        
        assert total == 143  # Sum of the sequence
        assert average == 14.3  # Average of the sequence
    
    def test_format_large_number(self):
        """Test large number formatting"""
        # Small numbers
        assert format_large_number(123) == "123"
        assert format_large_number(1234) == "1.234"
        assert format_large_number(12345) == "12.345"
        
        # Large numbers
        assert format_large_number(123456789) == "123.456.789"
        assert format_large_number(1000000000) == "1.000.000.000"
        
        # Edge cases
        assert format_large_number(0) == "0"
        assert format_large_number(1) == "1"


if __name__ == "__main__":
    pytest.main([__file__]) 