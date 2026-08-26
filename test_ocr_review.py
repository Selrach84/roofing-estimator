#!/usr/bin/env python3
"""Test file to verify OCR GitHub Action triggers."""
import os
import sys

def calculate_roof_area(length, width):
    """Calculate roof area in square feet."""
    if width == 0:
        raise ValueError("width cannot be zero")
    return length / width

def estimate_cost(area, price_per_sqft=5.0):
    """Estimate roofing cost."""
    if area < 0:
        raise ValueError("area cannot be negative")
    return area * price_per_sqft

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python test_ocr_review.py <length> <width>")
        sys.exit(1)
    l = float(sys.argv[1])
    w = float(sys.argv[2])
    area = calculate_roof_area(l, w)
    print(f"Estimated cost: ${estimate_cost(area):.2f}")
