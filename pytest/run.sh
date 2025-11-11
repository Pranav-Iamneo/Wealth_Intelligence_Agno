#!/bin/bash

# Test runner script for Wealth Intelligence System
# Runs pytest with HTML report generation

echo "Running Wealth Intelligence System Test Suite..."
echo "================================================"

cd "$(dirname "$0")"

pytest tests.py -v --html=test_report.html --self-contained-html

echo ""
echo "Test execution complete!"
echo "View detailed report: test_report.html"
