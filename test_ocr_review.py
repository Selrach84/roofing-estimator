#!/usr/bin/env python3
"""Test file to verify OCR GitHub Action triggers."""
import os

def calculate_roof_area(length, width):
    """Calculate roof area in square feet."""
    # Bug: division by zero if width is 0
    return length / width

def estimate_cost(area, price_per_sqft=5.0):
    """Estimate roofing cost."""
    # Bug: no validation on area
    return area * price_per_sqft

if __name__ == "__main__":
    # Bug: no argument validation
    l = float(sys.argv[1])  # Missing import sys
    w = float(sys.argv[2])
    area = calculate_roof_area(l, w)
    print(f"Estimated cost: ${estimate_cost(area):.2f}")
